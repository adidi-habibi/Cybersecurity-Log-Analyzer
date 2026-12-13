const search=document.querySelector('#search'), severity=document.querySelector('#severity');
function filter(){document.querySelectorAll('tbody tr').forEach(row=>{row.hidden=!(row.textContent.toLowerCase().includes(search.value.toLowerCase())&&(severity.value==='All'||row.dataset.severity===severity.value));});}
search.addEventListener('input',filter);severity.addEventListener('change',filter);
