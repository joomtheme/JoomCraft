<?php
/**
 * Copyright (C) 2026 Joomla! Türkiye
 * GNU General Public License version 2; see LICENSE.
 */
namespace JoomCraft\Module\Notice\Site\Rule;

defined('_JEXEC') or die;

use Joomla\CMS\Form\Form;
use Joomla\CMS\Form\FormRule;
use Joomla\Registry\Registry;

final class NoticetextRule extends FormRule
{
    public function test(\SimpleXMLElement $element, $value, $group = null, ?Registry $input = null, ?Form $form = null): bool
    {
        // Optional single-line plain text, max 500 Unicode code points.
        // Reject malformed UTF-8, non-string values and control/line separators.
        // HTML-looking text is allowed as literal text; escape it on output.
        // Joomla Form::validate retrieves values through Registry::get().
        // An empty optional value is returned as null, not an empty string.
        if ($value === null || $value === '') {
            return !in_array((string) $element['required'], ['true', 'required'], true);
        }

        return is_string($value)
            && strlen($value) <= 2000
            && preg_match('/\A[^\p{Cc}\p{Zl}\p{Zp}]{0,500}\z/u', $value) === 1;
    }
}
