import os

os.makedirs("templates", exist_ok=True)

dashboard = """
<!DOCTYPE html>
<html>

<head>

<title>OSSO Digital Dashboard</title>

<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

<style>

body{
background:#0f172a;
color:white;
font-family:Arial;
}

.sidebar{
width:220px;
height:100vh;
background:#020617;
position:fixed;
padding:20px;
}

.logo{
font-size:22px;
color:#22c55e;
font-weight:bold;
margin-bottom:30px;
}

.menu a{
display:block;
color:#94a3b8;
text-decoration:none;
margin-bottom:10px;
}

.menu a:hover{
color:white;
}

.content{
margin-left:240px;
padding:40px;
}

.card{
background:#1e293b;
border:none;
}

table{
color:white;
}

</style>

</head>

<body>

<div class="sidebar">

<div class="logo">OSSO Digital</div>

<div class="menu">
<a href="/dashboard">Dashboard</a>
<a href="#">Leads</a>
<a href="#">Agenda</a>
<a href="#">Financeiro</a>
</div>

</div>

<div class="content">

<h2>Dashboard</h2>

<div class="row">

<div class="col-md-4">
<div class="card p-3">
<h5>Total Leads</h5>
<h2>{{total}}</h2>
</div>
</div>

</div>

<br>

<table class="table table-dark table-striped">

<thead>
<tr>
<th>ID</th>
<th>Nome</th>
<th>Telefone</th>
<th>Mensagem</th>
<th>WhatsApp</th>
</tr>
</thead>

<tbody>

{% for lead in leads %}

<tr>

<td>{{lead[0]}}</td>
<td>{{lead[1]}}</td>
<td>{{lead[2]}}</td>
<td>{{lead[3]}}</td>

<td>
<a class="btn btn-success btn-sm"
href="https://wa.me/55{{lead[2]}}"
target="_blank">
WhatsApp
</a>
</td>

</tr>

{% endfor %}

</tbody>

</table>

</div>

</body>
</html>
"""

open("templates/dashboard.html","w",encoding="utf-8").write(dashboard)

print("🔥 Dashboard profissional criado")