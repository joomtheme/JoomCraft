<?php
/**
 * Copyright (C) 2026 Joomla! Türkiye
 * GNU General Public License version 2; see LICENSE.
 */

use Joomla\CMS\Factory;
use Joomla\CMS\Language\Text;
use Joomla\CMS\Uri\Uri;

defined('_JEXEC') or die;

$app = Factory::getApplication();
$wa = $this->getWebAssetManager();
$wa->useStyle('template.joomcraft-documentation');
$escape = static fn ($value): string => htmlspecialchars((string) $value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
$hasSidebar = (bool) $this->countModules('sidebar');
$hasNavigation = (bool) $this->countModules('navigation');
?>
<!doctype html>
<html lang="<?php echo $escape($this->language); ?>" dir="<?php echo $escape($this->direction); ?>">
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <jdoc:include type="metas" />
    <jdoc:include type="styles" />
    <jdoc:include type="scripts" />
</head>
<body class="jc-site" data-jc-template="documentation">
    <a class="jc-skip" href="#jc-main"><?php echo $escape(Text::_('TPL_JOOMCRAFT_DOCUMENTATION_SKIP')); ?></a>
    <header class="jc-header">
        <div class="jc-shell">
            <a class="jc-brand" href="<?php echo $escape(Uri::root()); ?>"><?php echo $escape($app->get('sitename')); ?></a>
            <?php if ($this->countModules('header')) : ?>
                <jdoc:include type="modules" name="header" style="none" />
            <?php endif; ?>
        </div>
    </header>
    <div class="jc-shell jc-content<?php echo $hasSidebar ? ' jc-content--sidebar' : ''; ?><?php echo $hasNavigation ? ' jc-content--docnav' : ''; ?>">
        <?php if ($hasNavigation) : ?>
            <div class="jc-docnav">
                <nav class="jc-nav" aria-label="<?php echo $escape(Text::_('TPL_JOOMCRAFT_DOCUMENTATION_NAVIGATION')); ?>">
                    <jdoc:include type="modules" name="navigation" style="none" />
                </nav>
            </div>
        <?php endif; ?>
        <main id="jc-main" tabindex="-1">
            <jdoc:include type="message" />
            <jdoc:include type="component" />
        </main>
        <?php if ($hasSidebar) : ?>
            <aside class="jc-sidebar">
                <jdoc:include type="modules" name="sidebar" style="html5" />
            </aside>
        <?php endif; ?>
    </div>
    <?php if ($this->countModules('footer')) : ?>
        <footer class="jc-footer">
            <div class="jc-shell">
                <jdoc:include type="modules" name="footer" style="none" />
            </div>
        </footer>
    <?php endif; ?>
</body>
</html>
