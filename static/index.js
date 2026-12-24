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

function buildForm(){
  const modelId = document.getElementById('model').value;
  const fields = MODELS[modelId].fields;
  let html = '';
  for(const f of fields){
    if(f.type == 'number'){
      html += `<label>${f.label}<input type="number" id="${f.key}"></label>`;
    }
    else if(f.type == 'select'){
      let option = '';
      for(const value of f.options){
        option += `<option value="${value}">${value}</option>`
      }
      html += `<label>${f.label}<select id="${f.key}">${option}</select></label>`;
    }
    else if(f.type == 'checkbox'){
      html += `<label>${f.label}<input type="checkbox" id="${f.key}"></label>`;
    }
    else if(f.type == 'radio'){
      html += `<p>${f.label}</p>`;
      Object.keys(f.maps).forEach((option, index) => {
        const checked = index === 0 ? 'checked' : '';
        html += `<label><input type="radio" name="${f.key}" value="${option}" ${checked}>${option}</label>`;
      });
    }
    
  }
  document.getElementById('fields').innerHTML = html;

}