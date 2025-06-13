document.getElementById('edadForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const fechaNacimiento = new Date(document.getElementById('fechaNacimiento').value);
    const hoy = new Date();
    
    if (fechaNacimiento > hoy) {
        alert('La fecha de nacimiento no puede ser en el futuro');
        return;
    }
    
    let años = hoy.getFullYear() - fechaNacimiento.getFullYear();
    let meses = hoy.getMonth() - fechaNacimiento.getMonth();
    let dias = hoy.getDate() - fechaNacimiento.getDate();
    
    if (dias < 0) {
        meses--;
        // Obtener el último día del mes anterior
        const ultimoDiaMesAnterior = new Date(
            hoy.getFullYear(), 
            hoy.getMonth(), 
            0
        ).getDate();
        dias += ultimoDiaMesAnterior;
    }
    
    if (meses < 0) {
        años--;
        meses += 12;
    }
    
    let edadTexto = `${años} años`;
    if (meses > 0 || dias > 0) {
        edadTexto += `, ${meses} meses`;
        if (dias > 0) {
            edadTexto += ` y ${dias} días`;
        }
    }
    
    document.getElementById('edad-exacta').textContent = edadTexto;
    document.getElementById('resultado').classList.remove('d-none');
});