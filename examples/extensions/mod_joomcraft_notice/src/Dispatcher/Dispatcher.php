<?php
/**
 * Copyright (C) 2026 Joomla! Türkiye
 * GNU General Public License version 2; see LICENSE.
 */
namespace JoomCraft\Module\Notice\Site\Dispatcher;

defined('_JEXEC') or die;

use Joomla\CMS\Dispatcher\AbstractModuleDispatcher;
use Joomla\CMS\Language\Text;

final class Dispatcher extends AbstractModuleDispatcher
{
    protected function getLayoutData(): array
    {
        $data = parent::getLayoutData();
        $value = $data['params']->get('message', '');
        $message = is_string($value) ? trim($value) : '';
        $data['notice'] = $message === '' ? Text::_('MOD_JOOMCRAFT_NOTICE_DEFAULT') : $message;

        return $data;
    }
}
