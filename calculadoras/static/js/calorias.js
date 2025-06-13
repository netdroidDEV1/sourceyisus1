document.getElementById('caloriasForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const sexo = document.querySelector('input[name="sexo"]:checked').value;
    const edad = parseInt(document.getElementById('edad').value);
    const peso = parseFloat(document.getElementById('peso').value);
    const altura = parseInt(document.getElementById('altura').value);
    const actividad = parseFloat(document.getElementById('actividad').value);
    
    if (isNaN(edad) || isNaN(peso) || isNaN(altura) || 
        edad <= 0 || peso <= 0 || altura <= 0) {
        alert('Por favor ingresa valores válidos');
        return;
    }
    
    let tmb; // Tasa Metabólica Basal
    
    if (sexo === 'hombre') {
        tmb = 88.362 + (13.397 * peso) + (4.799 * altura) - (5.677 * edad);
    } else {
        tmb = 447.593 + (9.247 * peso) + (3.098 * altura) - (4.330 * edad);
    }
    
    const caloriasDiarias = Math.round(tmb * actividad);
    
    document.getElementById('calorias').textContent = `${caloriasDiarias} kcal`;
    document.getElementById('resultado').classList.remove('d-none');
});