<?php
/**
 * Disposable synthetic public-content fixture, never a production migration.
 * Copyright (C) 2026 Joomla! Türkiye; GNU GPL v2, see LICENSE.
 */
if (PHP_SAPI !== 'cli' || $argc !== 2 || !in_array($argv[1], ['editorial', 'institutional', 'documentation'], true)) {
    exit(1);
}
require '/var/www/html/configuration.php';
$config = new JConfig();
if ($config->host !== 'db' || $config->db !== 'joomlab' || $config->user !== 'joomlab'
    || $config->sitename !== 'JoomLab Fixture'
    || !preg_match('/^[a-zA-Z0-9_]+$/D', $config->dbprefix)) {
    fwrite(STDERR, "Refusing non-fixture database\n");
    exit(1);
}
mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$db = new mysqli('db', $config->user, $config->password, $config->db);
$db->set_charset('utf8mb4');
$data = json_decode(file_get_contents('/joomlab/showcase-content.json'), true, 512, JSON_THROW_ON_ERROR)[$argv[1]];
$prefix = $config->dbprefix;
$content = $prefix . 'content';
$front = $prefix . 'content_frontpage';
$categories = $prefix . 'categories';
$assets = $prefix . 'assets';
$menu = $prefix . 'menu';
$modules = $prefix . 'modules';
$assign = $prefix . 'modules_menu';
$users = $prefix . 'users';

function only(mysqli_result $rows): array
{
    if ($rows->num_rows !== 1) {
        throw new RuntimeException('Expected exactly one fixture row');
    }
    return $rows->fetch_assoc();
}

$stage = 'fixture-preconditions';
$db->begin_transaction();
try {
    if ((int) $db->query("SELECT COUNT(*) FROM `$content`")->fetch_row()[0] !== 0) {
        throw new RuntimeException('Fixture requires empty article inventory');
    }
    $stage = 'select-category';
    $category = only($db->query("SELECT id, asset_id FROM `$categories` WHERE extension='com_content' AND alias='uncategorised' AND published=1 AND access=1"));
    $stage = 'select-author';
    $author = only($db->query("SELECT id FROM `$users` WHERE username='joomlabadmin' AND email='tester@example.invalid'"));
    $stage = 'select-home';
    $home = only($db->query("SELECT id, menutype, component_id FROM `$menu` WHERE client_id=0 AND home=1 AND published=1"));
    $params = ['show_title'=>1, 'link_titles'=>1, 'show_intro'=>1, 'show_author'=>0,
        'show_category'=>0, 'show_parent_category'=>0, 'show_publish_date'=>0,
        'show_create_date'=>0, 'show_modify_date'=>0, 'show_hits'=>0, 'show_tags'=>0,
        'show_item_navigation'=>0, 'show_readmore'=>1, 'show_readmore_title'=>0,
        'show_noauth'=>0, 'show_page_heading'=>0];
    $articleParams = json_encode($params, JSON_THROW_ON_ERROR);
    $ids = [];
    foreach ($data['articles'] as $i => [$title, $intro, $body]) {
        $alias = 'joomcraft-' . $argv[1] . '-' . ($i + 1);
        $intro = '<p>' . htmlspecialchars($intro, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') . '</p>';
        $stage = 'insert-article';
        $insert = $db->prepare("INSERT INTO `$content` (`title`,`alias`,`introtext`,`fulltext`,`state`,`catid`,`created`,`created_by`,`modified`,`modified_by`,`images`,`urls`,`attribs`,`ordering`,`metadesc`,`access`,`metadata`,`featured`,`language`)
            VALUES (?,?,?,?,1,?,UTC_TIMESTAMP(),?,UTC_TIMESTAMP(),?,'{}','{}',?,?,'',1,'{}',1,'*')");
        $insert->execute([$title, $alias, $intro, $body, (int) $category['id'], (int) $author['id'], (int) $author['id'], $articleParams, $i+1]);
        $id = $db->insert_id;
        $ids[] = $id;
        $stage = 'insert-featured';
        $db->prepare("INSERT INTO `$front` (`content_id`,`ordering`) VALUES (?,?)")->execute([$id,$i+1]);
        // Maintain the native article asset nested set beneath the category.
        $stage = 'insert-asset';
        $parent = (int) $category['asset_id'];
        $asset = only($db->query("SELECT rgt,level FROM `$assets` WHERE id=$parent FOR UPDATE"));
        $right = (int) $asset['rgt'];
        $level = (int) $asset['level'] + 1;
        $db->query("UPDATE `$assets` SET rgt=rgt+2 WHERE rgt >= $right");
        $db->query("UPDATE `$assets` SET lft=lft+2 WHERE lft > $right");
        $db->prepare("INSERT INTO `$assets` (`parent_id`,`lft`,`rgt`,`level`,`name`,`title`,`rules`) VALUES (?,?,?,?,?,?,'{}')")
           ->execute([$parent,$right,$right+1,$level,'com_content.article.'.$id,substr($title,0,100)]);
        $assetId = $db->insert_id;
        $db->prepare("UPDATE `$content` SET asset_id=? WHERE id=?")->execute([$assetId,$id]);
        // Native menu route for each article, inserted as a root child.
        $stage = 'insert-menu-item';
        $menuRoot = only($db->query("SELECT rgt FROM `$menu` WHERE id=1 FOR UPDATE"));
        $r = (int) $menuRoot['rgt'];
        $db->query("UPDATE `$menu` SET rgt=rgt+2 WHERE rgt >= $r");
        $db->query("UPDATE `$menu` SET lft=lft+2 WHERE lft > $r");
        $menuTitle = ['Read the feature', 'Explore resources', 'More information'][$i];
        if ($argv[1] === 'documentation') {
            $menuTitle = ['Getting started', 'Assets', 'Verification'][$i];
        } elseif ($argv[1] === 'institutional') {
            $menuTitle = ['Service guide', 'Resources', 'Support'][$i];
        }
        $link = 'index.php?option=com_content&view=article&id=' . $id;
        $db->prepare("INSERT INTO `$menu` (`menutype`,`title`,`alias`,`path`,`link`,`type`,`published`,`parent_id`,`level`,`component_id`,`access`,`img`,`params`,`lft`,`rgt`,`language`,`client_id`)
            VALUES (?,?,?,?,?,'component',1,1,1,?,1,'',?,?,?,'*',0)")
           ->execute([$home['menutype'],$menuTitle,$alias,$alias,$link,(int) $home['component_id'],$articleParams,$r,$r+1]);
    }
    $stage = 'update-home';
    $homeParams = array_merge($params, ['show_page_heading'=>1,'page_heading'=>$data['heading'],
        'num_leading_articles'=>1,'num_intro_articles'=>2,'num_columns'=>2,'num_links'=>0,
        'orderby_sec'=>'front','show_pagination'=>2,'show_feed_link'=>0]);
    $db->prepare("UPDATE `$menu` SET params=?,template_style_id=0 WHERE id=?")
       ->execute([json_encode($homeParams,JSON_THROW_ON_ERROR),(int) $home['id']]);
    // Reuse the fresh installation's native menu module. Set all-pages assignment.
    $stage = 'configure-menu-module';
    $nav = only($db->query("SELECT id FROM `$modules` WHERE client_id=0 AND module='mod_menu'"));
    $navId = (int) $nav['id'];
    $navParams = json_encode(['menutype'=>$home['menutype'],'startLevel'=>1,'endLevel'=>0,'showAllChildren'=>1,'cache'=>0,'layout'=>'_:default'],JSON_THROW_ON_ERROR);
    $db->prepare("UPDATE `$modules` SET position='navigation',published=1,showtitle=0,params=? WHERE id=?")->execute([$navParams,$navId]);
    $db->prepare("DELETE FROM `$assign` WHERE moduleid=?")->execute([$navId]);
    $db->prepare("INSERT INTO `$assign` (`moduleid`,`menuid`) VALUES (?,0)")->execute([$navId]);
    $stage = 'insert-custom-modules';
    // Native custom HTML modules, public synthetic text only.
    foreach ([
        ['header','Edition','<p class="jc-kicker">'.htmlspecialchars($data['kicker'],ENT_QUOTES,'UTF-8').'</p>'],
        ['sidebar',$data['sidebar'],'<p>Sample content for JoomCraft. Explore the native article pages using the navigation menu.</p>'],
        ['footer','Demo notice','<p>JoomCraft design fixture · Fictional content · Development preview</p>'],
    ] as [$position,$title,$html]) {
        $db->prepare("INSERT INTO `$modules` (`title`,`content`,`position`,`published`,`module`,`access`,`showtitle`,`params`,`client_id`,`language`)
            VALUES (?,?,?,1,'mod_custom',1,0,'{\"prepare_content\":0,\"cache\":0}',0,'*')")->execute([$title,$html,$position]);
        $moduleId = $db->insert_id;
        $db->prepare("INSERT INTO `$assign` (`moduleid`,`menuid`) VALUES (?,0)")->execute([$moduleId]);
    }
    $stage = 'commit';
    $db->commit();
    echo json_encode(['heading'=>$data['heading'],'titles'=>array_column($data['articles'],0),'article_ids'=>$ids],JSON_THROW_ON_ERROR), "\n";
} catch (Throwable $e) {
    $db->rollback();
    // Fixed stage labels and numeric database error code only, no SQL or values.
    fwrite(STDERR, "Showcase fixture setup failed: " . $stage . " "
        . ($e instanceof mysqli_sql_exception ? 'database' : 'fixture') . " "
        . (int) $e->getCode() . "\n");
    exit(1);
}
