document.getElementById('prestamoForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const monto = parseFloat(document.getElementById('monto').value);
    const tasaAnual = parseFloat(document.getElementById('tasa').value);
    const plazoAnios = parseInt(document.getElementById('plazo').value);
    
    if (isNaN(monto) || isNaN(tasaAnual) || isNaN(plazoAnios) || 
        monto <= 0 || tasaAnual <= 0 || plazoAnios <= 0) {
        alert('Por favor ingresa valores válidos');
        return;
    }
    
    const tasaMensual = tasaAnual / 100 / 12;
    const plazoMeses = plazoAnios * 12;
    
    // Fórmula del pago mensual: P = (r*PV) / (1 - (1 + r)^-n)
    const pagoMensual = (tasaMensual * monto) / (1 - Math.pow(1 + tasaMensual, -plazoMeses));
    const totalPagar = pagoMensual * plazoMeses;
    const intereses = totalPagar - monto;
    
    document.getElementById('pago-mensual').textContent = `$${pagoMensual.toFixed(2)}`;
    document.getElementById('total-pagar').textContent = `$${totalPagar.toFixed(2)}`;
    document.getElementById('intereses').textContent = `$${intereses.toFixed(2)}`;
    
    document.getElementById('resultado').classList.remove('d-none');
});