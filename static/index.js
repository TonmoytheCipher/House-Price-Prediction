function getPrediction() {
      let size_sqft = Number(document.getElementById('size_sqft').value);
      let bedrooms = Number(document.getElementById('bedrooms').value);
      let floors = Number(document.getElementById('floors').value);
      let age = Number(document.getElementById('age').value);

      fetch('/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          size_sqft:size_sqft,
          bedrooms:bedrooms,
          floors:floors,
          age:age
        })
      })
        .then(res => res.json())
        .then(data => {
            if(data.error) {
              document.getElementById('result').innerText = data.error;
              return;
            }
            document.getElementById('result').innerText = 
                "Predicted price: $" + data.price.toFixed(2) + " thousand ";
        })

    }