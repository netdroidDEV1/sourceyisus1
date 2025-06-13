document.getElementById('divisasForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const monto = parseFloat(document.getElementById('monto').value);
    const monedaOrigen = document.getElementById('monedaOrigen').value;
    const monedaDestino = document.getElementById('monedaDestino').value;
    
    if (isNaN(monto) || monto <= 0) {
        alert('Por favor ingresa un monto válido');
        return;
    }
    
    if (monedaOrigen === monedaDestino) {
        document.getElementById('error').textContent = 'Las monedas de origen y destino no pueden ser iguales';
        document.getElementById('error').classList.remove('d-none');
        document.getElementById('resultado').classList.add('d-none');
        return;
    }
    
    try {
        // Usamos la API de exchangerate-api.com (versión gratuita)
        const response = await fetch(`https://api.exchangerate-api.com/v4/latest/${monedaOrigen}`);
        const data = await response.json();
        
        if (!data.rates || !data.rates[monedaDestino]) {
            throw new Error('No se pudo obtener la tasa de cambio');
        }
        
        const tasa = data.rates[monedaDestino];
        const montoConvertido = monto * tasa;
        
        document.getElementById('monto-origen').textContent = monto.toFixed(2);
        document.getElementById('moneda-origen').textContent = monedaOrigen;
        document.getElementById('monto-destino').textContent = montoConvertido.toFixed(2);
        document.getElementById('moneda-destino').textContent = monedaDestino;
        document.getElementById('moneda-base').textContent = monedaOrigen;
        document.getElementById('tasa-cambio').textContent = tasa.toFixed(6);
        document.getElementById('moneda-objetivo').textContent = monedaDestino;
        
        document.getElementById('resultado').classList.remove('d-none');
        document.getElementById('error').classList.add('d-none');
    } catch (error) {
        console.error('Error al obtener tasas de cambio:', error);
        document.getElementById('error').textContent = 'Error al obtener tasas de cambio. Por favor intenta nuevamente más tarde.';
        document.getElementById('error').classList.remove('d-none');
        document.getElementById('resultado').classList.add('d-none');
    }
});