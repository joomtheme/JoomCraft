<?php
/**
 * JoomLab fixture-only default style assignment. Not a Joomla extension.
 * Copyright (C) 2026 Joomla! Türkiye. See repository LICENSE.
 */
if (PHP_SAPI !== 'cli' || $argc > 2 || !in_array($argv[1] ?? 'starter', ['starter','editorial','institutional','documentation'], true)) {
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
$styles = $config->dbprefix . 'template_styles';
$template = 'joomcraft_' . ($argv[1] ?? 'starter');
$db->begin_transaction();
try {
    $query = $db->prepare("SELECT id FROM `$styles` WHERE client_id=0 AND template=? ORDER BY id FOR UPDATE");
    $query->execute([$template]);
    $rows = $query->get_result();
    if ($rows->num_rows !== 1) {
        throw new RuntimeException('Expected one installed starter style');
    }
    $id = (int) $rows->fetch_assoc()['id'];
    $db->query("UPDATE `$styles` SET home='0' WHERE client_id=0 AND home='1'");
    $db->query("UPDATE `$styles` SET home='1' WHERE client_id=0 AND id=$id");
    $db->commit();
    echo "Fixture style selected\n";
} catch (Throwable $e) {
    $db->rollback();
    fwrite(STDERR, "Fixture style selection failed\n");
    exit(1);
}
