document.getElementById('imcForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const peso = parseFloat(document.getElementById('peso').value);
    const altura = parseFloat(document.getElementById('altura').value) / 100; // Convertir a metros
    
    if (isNaN(peso) || isNaN(altura) || altura <= 0 || peso <= 0) {
        alert('Por favor ingresa valores válidos');
        return;
    }
    
    const imc = peso / (altura * altura);
    const resultadoDiv = document.getElementById('resultado');
    const imcValor = document.getElementById('imc-valor');
    const imcCategoria = document.getElementById('imc-categoria');
    
    imcValor.textContent = imc.toFixed(2);
    
    let categoria = '';
    let color = '';
    
    if (imc < 18.5) {
        categoria = 'Bajo peso';
        color = 'text-warning';
    } else if (imc < 25) {
        categoria = 'Peso normal';
        color = 'text-success';
    } else if (imc < 30) {
        categoria = 'Sobrepeso';
        color = 'text-warning';
    } else {
        categoria = 'Obesidad';
        color = 'text-danger';
    }
    
    imcCategoria.textContent = categoria;
    imcCategoria.className = `fw-bold ${color}`;
    
    resultadoDiv.classList.remove('d-none');
    resultadoDiv.className = `mt-4 p-3 rounded bg-light ${color}`;
});