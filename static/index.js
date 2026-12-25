let MODELS = {};
fetch('/models')
  .then(res => res.json())
  .then(data => {
    MODELS = data;
    const select = document.getElementById('model');
    for(const i in MODELS){
      select.innerHTML += `<option value="${i}">${MODELS[i].name}</option>`;
    }
    buildForm();
  });

function buildForm() {
  const modelId = document.getElementById('model').value;
  let inputs = '', checks = '', radios = '';

  for (const f of MODELS[modelId].fields) {
    if (f.type === 'number') {
      inputs += `<label>${f.label}<input type="number" id="${f.key}"></label>`;
    } else if (f.type === 'select') {
      const options = f.options.map(v => `<option value="${v}">${v}</option>`).join('');
      inputs += `<label>${f.label}<select id="${f.key}">${options}</select></label>`;
    } else if (f.type === 'checkbox') {
      checks += `<label class="choice"><input type="checkbox" id="${f.key}">${f.label}</label>`;
    } else if (f.type === 'radio') {
      const buttons = Object.keys(f.maps).map((o, i) =>
        `<label class="choice"><input type="radio" name="${f.key}" value="${o}" ${i === 0 ? 'checked' : ''}>${o}</label>`
      ).join('');
      radios += `<fieldset><legend>${f.label}</legend><div class="radio-row">${buttons}</div></fieldset>`;
    }
  }

  let html = `<div class="grid">${inputs}</div>`;
  if (checks) html += `<fieldset><legend>Features</legend><div class="grid">${checks}</div></fieldset>`;
  document.getElementById('fields').innerHTML = html + radios;
  document.getElementById('result').innerText = '';
}

function getPrediction(){
  const modelId = document.getElementById('model').value;
  const fields = MODELS[modelId].fields;
  let values = {};
  for(const f of fields){
    if(f.type == 'number' || f.type == 'select'){
      values[f.key] = Number(document.getElementById(f.key).value);
    }
    else if(f.type == 'checkbox'){
      values[f.key] = document.getElementById(f.key).checked;
    }
    else if(f.type == 'radio'){
      values[f.key] = document.querySelector(`input[name="${f.key}"]:checked`).value;
    }
  }

  fetch('/predict',{
    method:'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({model:modelId,values: values }) 
  })
    .then(res => res.json())
    .then(data => {
      const result = document.getElementById('result');
      if(data.error){
        result.innerText = data.error;
        return;
      }
      result.innerText = `Predicted Price: ${data.price.toFixed(2)} thousand`;
      
      
    });
}