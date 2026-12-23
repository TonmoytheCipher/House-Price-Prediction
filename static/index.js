let MODELS = {};
fetch('/models')
  .then(res => res.json())
  .then(data => {
    MODELS = data;
    const select = document.getElementById('model');
    for(const i in MODELS){
      select.innerHTML += `<option value="${id}">${MODELS[id].name}</option>`;
    }
    buildForm();
  });

function buildForm(){
  const modelId = document.getElementById('model').value;
  const fields = MODELS[modelId].fields;
  let html = '';
  for(const f of fields){
    if(f.fields == 'number'){
      html += `<label>${f.label}<input type="number" id="${f.key}"></label>`;
    }
    else if(f.fields == 'select'){
      html += `<label>${f.label}<input type="number" id="${f.key}"></label>`;
    }
    else if(f.fields == 'checkbox'){
      html += `<label>${f.label}<input type="number" id="${f.key}"></label>`;
    }
    else if(f.fields == 'radio'){
      html += `<label>${f.label}<input type="number" id="${f.key}"></label>`;
    }
    
  }
  document.getElementById('fields').innerHTML = html;

}