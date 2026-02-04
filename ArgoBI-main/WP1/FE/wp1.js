fetch("http://localhost:8001/wp1/seasons")
  .then(res => res.json())
  .then(data => {
    const box = document.getElementById("wp1-season");
    data.forEach(s => {
      const div = document.createElement("div");
      div.innerHTML = `
        <h4>Mùa vụ ${s.season_id}</h4>
        <p>Giai đoạn: ${s.growth_stage}</p>
        <p>Tuổi cây: ${s.plant_age} năm</p>
      `;
      box.appendChild(div);
    });
  });
