<?php
require __DIR__ . '/../private/libs/_code.php';
require __DIR__ . '/../private/libs/ku.php';

foreach (glob(__DIR__ . '/../private/views/contents/*.phtml') as $view) {
	require $view;
}
