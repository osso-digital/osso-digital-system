async function carregarLeads(){

try{

let res = await fetch("http://localhost:8000/leads")

let dados = await res.json()

document.getElementById("total_leads").innerText = dados.length

let html = ""

if(dados.length === 0){

html = `

<tr>
<td colspan="3" style="text-align:center;">
Nenhum lead ainda
</td>
</tr>
`

}else{

dados.forEach(l => {

let telefone = l.telefone.replace(/\D/g,'')

html += `

<tr>

<td>${l.nome}</td>

<td>
<a href="https://wa.me/${telefone}" target="_blank">
${l.telefone}
</a>
</td>

<td>${l.mensagem}</td>

</tr>
`

})

}

document.getElementById("leads_table").innerHTML = html

}catch(err){

console.error("Erro ao carregar leads:",err)

}

}

carregarLeads()

// Atualiza automaticamente a cada 10 segundos

setInterval(carregarLeads,10000)
