let globalData = null;

const nodeNamesTr = {
    "OnGiris": "Ön Giriş", "Merdiven": "Merdiven", "UBF": "UBF",
    "KAYUZEM": "KAYUZEM", "KonferansSalonu": "Konferans Salonu", "SosyalBilimler": "Sosyal Bilimler",
    "Fontaine": "Fontaine", "KesisimA": "Kesişim A", "Rektorluk": "Rektörlük",
    "KesisimB": "Kesişim B", "Kantin": "Kantin", "SporSalon": "Spor Salonu",
    "Basket": "Basketbol Sahası", "Tenis": "Tenis Kortu", "TeknikBilimler": "Teknik Bilimler",
    "Otopark1": "Otopark 1", "Otopark2": "Otopark 2", "MuhendislikFakultesi": "Mühendislik Fakültesi",
    "ArkaGiris": "Arka Giriş"
};

const positions = {
    "OnGiris": [150, 100], "Merdiven": [250, 150], "UBF": [350, 130],
    "KAYUZEM": [500, 90], "KonferansSalonu": [650, 120], "SosyalBilimler": [750, 320],
    "Fontaine": [600, 350], "KesisimA": [430, 220], "Rektorluk": [470, 420],
    "KesisimB": [670, 500], "Kantin": [300, 360], "SporSalon": [170, 330],
    "Basket": [110, 500], "Tenis": [240, 560], "TeknikBilimler": [620, 590],
    "Otopark1": [850, 410], "Otopark2": [850, 640], "MuhendislikFakultesi": [400, 600],
    "ArkaGiris": [800, 240]
};

const graphStructure = {
    "OnGiris": ["Merdiven", "KAYUZEM", "SosyalBilimler"],
    "Merdiven": ["OnGiris", "UBF"],
    "UBF": ["Merdiven", "KesisimA"],
    "KAYUZEM": ["OnGiris", "KonferansSalonu", "KesisimA"],
    "KonferansSalonu": ["KAYUZEM", "KesisimA"],
    "SosyalBilimler": ["OnGiris", "Fontaine"],
    "Fontaine": ["SosyalBilimler", "KesisimA", "Rektorluk"],
    "KesisimA": ["UBF", "KAYUZEM", "KonferansSalonu", "Fontaine", "Rektorluk"],
    "Rektorluk": ["KesisimA", "Fontaine", "KesisimB", "Kantin", "TeknikBilimler"],
    "KesisimB": ["Rektorluk", "TeknikBilimler", "Otopark1"],
    "Kantin": ["Rektorluk", "SporSalon"],
    "SporSalon": ["Kantin", "Basket", "Tenis"],
    "Basket": ["SporSalon"],
    "Tenis": ["SporSalon"],
    "TeknikBilimler": ["Rektorluk", "KesisimB", "Otopark2"],
    "Otopark1": ["KesisimB", "Otopark2"],
    "Otopark2": ["TeknikBilimler", "Otopark1", "MuhendislikFakultesi"],
    "MuhendislikFakultesi": ["Otopark2", "ArkaGiris"],
    "ArkaGiris": ["MuhendislikFakultesi"]
};

window.addEventListener('DOMContentLoaded', () => {
    initSelects();
    loadStaticMap();
});

function initSelects() {
    const startSel = document.getElementById('startSelect');
    const targetSel = document.getElementById('targetSelect');
    Object.keys(nodeNamesTr).forEach(key => {
        startSel.add(new Option(nodeNamesTr[key], key));
        targetSel.add(new Option(nodeNamesTr[key], key));
    });
    startSel.value = "OnGiris";
    targetSel.value = "Otopark2";
}

function switchTab(tabName) {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
    if(tabName === 'navigasyon') {
        document.querySelectorAll('.tab-btn')[0].classList.add('active');
        document.getElementById('navigasyonTab').classList.add('active');
    } else {
        document.querySelectorAll('.tab-btn')[1].classList.add('active');
        document.getElementById('karsilastirmaTab').classList.add('active');
    }
}

function loadStaticMap() {
    const svg = document.getElementById('campusMap');
    svg.innerHTML = '';
    
    let bgGroup = document.createElementNS('http://www.w3.org/2000/svg', 'g');
    bgGroup.id = "bg-edges";
    svg.appendChild(bgGroup);

    let routesGroup = document.createElementNS('http://www.w3.org/2000/svg', 'g');
    routesGroup.id = "active-routes-group";
    svg.appendChild(routesGroup);

    let processedEdges = new Set();
    Object.keys(graphStructure).forEach(u => {
        graphStructure[u].forEach(v => {
            let edgeKey = [u, v].sort().join('-');
            if (!processedEdges.has(edgeKey)) {
                processedEdges.add(edgeKey);
                let line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
                line.setAttribute('x1', positions[u][0]);
                line.setAttribute('y1', positions[u][1]);
                line.setAttribute('x2', positions[v][0]);
                line.setAttribute('y2', positions[v][1]);
                line.setAttribute('class', 'map-edge');
                bgGroup.appendChild(line);
            }
        });
    });

    Object.keys(positions).forEach(key => {
        let g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        let circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        circle.setAttribute('cx', positions[key][0]);
        circle.setAttribute('cy', positions[key][1]);
        circle.setAttribute('r', 12);
        circle.setAttribute('class', 'map-node');
        circle.setAttribute('id', `node-${key}`);
        
        let text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        text.setAttribute('x', positions[key][0] + 18);
        text.setAttribute('y', positions[key][1] + 5);
        text.setAttribute('class', 'node-label');
        text.textContent = nodeNamesTr[key];

        g.appendChild(circle);
        g.appendChild(text);
        svg.appendChild(g);
    });
}

function calculateRoutes() {
    const start = document.getElementById('startSelect').value;
    const target = document.getElementById('targetSelect').value;

    fetch('/api/navigate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ start, target })
    })
    .then(res => res.json())
    .then(data => {
        globalData = data;
        updateTextMetrics(data);
        renderAllPathsSimultaneously();
    });
}

function updateTextMetrics(data) {
    const algos = ['astar', 'bfs', 'dfs'];
    algos.forEach(alg => {
        const d = data[alg].distance;
        document.getElementById(`${alg}dist`).textContent = `${d} m`;
        document.getElementById(`t-${alg}dist`).textContent = d;
        document.getElementById(`${alg}nodes`).textContent = data[alg].nodes;
        document.getElementById(`t-${alg}nodes`).textContent = data[alg].nodes;
        document.getElementById(`${alg}time`).textContent = `${Math.ceil(d / 80)} dk`;

        const itinList = document.getElementById(`${alg}Itinerary`);
        itinList.innerHTML = '';
        const path = data[alg].path;
        for(let i=0; i<path.length-1; i++) {
            let li = document.createElement('li');
            li.textContent = `${nodeNamesTr[path[i]]} → ${nodeNamesTr[path[i+1]]}`;
            itinList.appendChild(li);
        }
    });
}

function renderAllPathsSimultaneously() {
    if (!globalData) return;

    let routesGroup = document.getElementById('active-routes-group');
    if (!routesGroup) {
        routesGroup = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        routesGroup.id = 'active-routes-group';
        document.getElementById('campusMap').appendChild(routesGroup);
    }
    routesGroup.innerHTML = ''; 

    document.querySelectorAll('.map-node').forEach(el => {
        el.classList.remove('active');
        el.style.fill = "white"; 
    });

    const algos = [
        { name: 'bfs', className: 'path-bfs' },
        { name: 'dfs', className: 'path-dfs' },
        { name: 'astar', className: 'path-astar' }
    ];

    algos.forEach(alg => {
        const path = globalData[alg.name].path;
        if (!path || path.length < 2) return;

        let pointsArray = [];
        path.forEach(nodeKey => {
            if (positions[nodeKey]) {
                pointsArray.push(`${positions[nodeKey][0]},${positions[nodeKey][1]}`);
                
                let nodeEl = document.getElementById(`node-${nodeKey}`);
                if (nodeEl) nodeEl.classList.add('active');
            }
        });

        let polyline = document.createElementNS('http://www.w3.org/2000/svg', 'polyline');
        polyline.setAttribute('points', pointsArray.join(' '));
        polyline.setAttribute('class', `dynamic-path ${alg.className}`);
        routesGroup.appendChild(polyline);
    });
}

function highlightRoute(algo) {
    document.querySelectorAll('.route-option').forEach(card => card.classList.remove('active-route'));
    if(algo === 'astar') document.querySelectorAll('.route-option')[0].classList.add('active-route');
    if(algo === 'bfs') document.querySelectorAll('.route-option')[1].classList.add('active-route');
    if(algo === 'dfs') document.querySelectorAll('.route-option')[2].classList.add('active-route');
}