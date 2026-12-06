<?php
/**
 */
class _code
{
    #
    static function start()
    {
        ob_start();
	}

    #
    static function end($example, $lang='html')
    {
        $content['result'] = trim(ob_get_contents());
        ob_end_clean();
		static $snippets;
		$file = __DIR__ . '/snippets.json';
		$snippets ??= is_file($file) ? (json_decode(file_get_contents($file), true) ?: []) : [];
		$text = str_replace("\r\n", "\n", $content['result']);
		$key = hash('sha256', $lang . "\n" . $text);
		$source = $snippets[$key] ?? htmlspecialchars($content['result'], ENT_QUOTES, 'UTF-8');
		$example = htmlspecialchars($example, ENT_QUOTES, 'UTF-8');
		$lang = htmlspecialchars($lang, ENT_QUOTES, 'UTF-8');
		$content['code'] = "<pre><code data-example=\"$example\" data-language=\"$lang\">$source</code></pre>";
        return $content;
	}

    #
    static function endWithResult($class, $lang='html')
    {
        $array = self::end($class, $lang);
        return $array['result'] . $array['code'];
	}

    #
    static function inc($file, $lang='html')
    {
        self::start();
            include $file;
        self::end(pathinfo($file, PATHINFO_FILENAME), $lang);
	}

    #
    static function incWithResult($file, $lang='html')
    {
        self::start();
            include $file;
        self::endWithResult(pathinfo($file, PATHINFO_FILENAME), $lang);
	}
}
