$name = 'VALORANT';
$p = Get-Process -Name $name -ErrorAction SilentlyContinue;
if ($p) { $p.PriorityClass = 'High' }
