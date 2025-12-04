// Inicializa o mapa em São Paulo
var map = L.map('map').setView([-23.5505, -46.6333], 12);

// Adiciona o mapa base do OpenStreetMap
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
  attribution: '&copy; OpenStreetMap contributors'
}).addTo(map);

// Lista de hemocentros (exemplo)
var hemocentros = [
  { nome: "Hemocentro São Paulo", lat: -23.561684, lng: -46.655981 },
  { nome: "Santa Casa Hemocentro", lat: -23.536628, lng: -46.650215 },
  { nome: "Hospital das Clínicas", lat: -23.557707, lng: -46.668470 },
  { nome: "Hemocentro de São José do Rio Preto", lat: -20.82730000, lng: -49.40020000 },
  { nome: "HEMORIO – Hemocentro Coordenador", lat: -22.9091, lng: -43.1897 },
  { nome: "Hemocentro Regional de Vassouras", lat: -22.39727200, lng: -43.65361000 },
  { nome: "Hemocentro Regional de Santo Antônio de Pádua", lat: -21.53007, lng: -42.19638 }
];

// Adiciona os marcadores no mapa
hemocentros.forEach(function(h){
  L.marker([h.lat, h.lng]).addTo(map)
    .bindPopup("<b>" + h.nome + "</b>");
});
