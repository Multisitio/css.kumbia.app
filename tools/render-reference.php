<?php
require __DIR__ . '/../private/libs/_code.php';
require __DIR__ . '/../private/libs/ku.php';
require __DIR__ . '/../private/models/contents.php';

function renderPage(string $slug): string
{
	ob_start();
	require __DIR__ . '/../private/views/contents/' . $slug . '.phtml';
	return ob_get_clean();
}

$pages = [];
foreach ((new Contents())->all() as $key => $label) {
	$slug = explode('#', $key, 2)[0];
	$pages[] = [$slug, $label, renderPage($slug)];
}
echo json_encode($pages, JSON_THROW_ON_ERROR);
