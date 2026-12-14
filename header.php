#!/usr/bin/php-cgi
<?php

declare(strict_types=1);


$template = file_get_contents(__DIR__ . '/header.html');

if ($template === false) {
    http_response_code(500);
    exit('Unable to load the header.');
}

$logState = isset($_COOKIE['user']) ? $_COOKIE['user'] != 'NULL'?'logout' : 'login' : 'login';

header('Content-Type: text/html; charset=UTF-8');
echo str_replace('*logState*', $logState, $template);
?>
