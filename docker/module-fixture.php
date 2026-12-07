<?php
/**
 * JoomLab-only module setup for a fresh disposable fixture database.
 * Copyright (C) 2026 Joomla! Türkiye. See repository LICENSE.
 */
if (PHP_SAPI !== 'cli' || $argc !== 2 || !in_array($argv[1], ['default', 'custom', 'hide'], true)) {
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
$modules = $config->dbprefix . 'modules';
$menu = $config->dbprefix . 'modules_menu';
$db->begin_transaction();
try {
    $rows = $db->query("SELECT id FROM `$modules` WHERE client_id=0 AND module='mod_joomcraft_notice' FOR UPDATE");
    if ($rows->num_rows !== 1) {
        throw new RuntimeException('Expected one installed module instance');
    }
    $id = (int) $rows->fetch_assoc()['id'];
    $published = $argv[1] === 'hide' ? 0 : 1;
    $message = $argv[1] === 'custom' ? '<em>JoomLab dynamic notice</em> & check' : '';
    $params = json_encode(['message' => $message, 'cache' => 0], JSON_THROW_ON_ERROR);
    $update = $db->prepare("UPDATE `$modules` SET position='header', published=?, showtitle=0, access=1, language='*', params=? WHERE id=? AND client_id=0");
    $update->bind_param('isi', $published, $params, $id);
    $update->execute();
    $delete = $db->prepare("DELETE FROM `$menu` WHERE moduleid=?");
    $delete->bind_param('i', $id);
    $delete->execute();
    $insert = $db->prepare("INSERT INTO `$menu` (moduleid, menuid) VALUES (?, 0)");
    $insert->bind_param('i', $id);
    $insert->execute();
    // The fresh administrator's first-login guided tour can redirect browser tests.
    // Opt out only for the known disposable fixture account; keep Joomla ACL,
    // CSRF, validation and the guided-tours plugin itself unchanged.
    $users = $config->dbprefix . 'users';
    $fixtureUser = $db->query("SELECT id, params FROM `$users` WHERE username='joomlabadmin' AND email='tester@example.invalid' FOR UPDATE");
    if ($fixtureUser->num_rows !== 1) {
        throw new RuntimeException('Expected the disposable administrator');
    }
    $account = $fixtureUser->fetch_assoc();
    $preferences = json_decode($account['params'] ?: '{}', false, 512, JSON_THROW_ON_ERROR);
    if (!is_object($preferences)) {
        throw new RuntimeException('Expected administrator preferences object');
    }
    $preferences->allowTourAutoStart = 0;
    $encoded = json_encode($preferences, JSON_THROW_ON_ERROR);
    $userId = (int) $account['id'];
    $optOut = $db->prepare("UPDATE `$users` SET params=? WHERE id=?");
    $optOut->bind_param('si', $encoded, $userId);
    $optOut->execute();
    $db->commit();
    echo "Fixture module state selected: $id\n";
} catch (Throwable $e) {
    $db->rollback();
    fwrite(STDERR, "Fixture module setup failed\n");
    exit(1);
}
