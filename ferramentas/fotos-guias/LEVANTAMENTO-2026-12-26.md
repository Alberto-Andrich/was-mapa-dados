# Quantas fotos cada guia mostra (levantamento de 26/12/2026)

**Resposta: 248 dos 503 guias mostram 1 foto só. Os outros 255 mostram 3 ou mais. Nenhum mostra 2, nenhum está sem foto.**

| Fotos | Guias |
|---|---|
| 1 | 248 |
| 2 | 0 |
| 3 | 3 |
| 4 | 19 |
| 5 ou mais | 233 (5: 96; 6: 4; 7: 20; 8 ou mais: 113) |
| **Total** | **503** |

4 ou mais: **252** guias. Garden Route e Otter Trail: 1, como o Alberto viu.

## De onde vem e de que dia é
- Contagem: `v1/mapa-aventura/guias/fotos/pt-*.json`, o álbum que o mapa mostra, montado com as fotos do corpo de cada guia. Os arquivos são de **25/12/2026, 17h52**, depois das galerias dos lotes 1 a 3.
- Conferido com os corpos guardados em `backup-webflow/`: em 247 dos 248 guias de 1 foto, o corpo tem mesmo 1 foto só (103 deles em cópia de 26/12; 3 de 25/12; os outros 141 em cópia mais antiga). Falta conferir `citadelle-laferriere`, sem corpo no repositório.
- Os 116 guias dos lotes 1, 2 e 3 aparecem nos backups da gravação das galerias.
- O álbum do mapa para em 8: quem tem 8 pode ter mais na página.
- **Não abri o site nem o CMS.** Se alguém mudou uma foto depois das 17h52 de 25/12, não está aqui.

## Os 248 com 1 foto
Ordem de `prioridade.json`: fama do lugar, escolhida à mão. **Não há medida de acesso por guia no repositório**, então "mais procurado" aqui é julgamento, não número.

- **entrada**: tem foto no script do bloco de destinos da página inicial (`destinos-atlas-1.0.40.js`). Esse bloco também mostra destinos vindos do CMS, que daqui não dá para listar: sem a marca, o guia pode aparecer lá mesmo assim. **mapa**: tem ficha própria no Mapa da aventura ligada ao guia. **laço**: citado em "Laços de aventura".
- Os Laços ligam pessoas a pessoas, não a guias. Procurei os nomes dos 248 lugares nos textos: só o Chimborazo aparece (Humboldt).
- **Lote 4**: entra agora. Aviso: o que o próprio mapa marca hoje.

| Nº | Guia | Lugar | País | Aparece em | Aviso | Lote 4 |
|---|---|---|---|---|---|---|
| 73 | `hegra-alula` | Hegra | Arábia Saudita | entrada | cautela |  |
| 82 | `old-havana` | Havana Velha | Cuba | - | cautela |  |
| 83 | `dead-sea` | Mar Morto | Jordânia, Palestina, Israel | - | cautela |  |
| 119 | `cotopaxi-volcano` | Vulcão Cotopaxi | Equador | entrada, mapa |  | **sim** |
| 121 | `carretera-austral` | Carretera Austral | Chile | entrada, mapa |  | **sim** |
| 122 | `manaus-meeting-of-waters` | Manaus e o Encontro das Águas | Brasil | entrada |  | **sim** |
| 123 | `alter-do-chao` | Alter do Chão | Brasil | entrada |  | **sim** |
| 124 | `anavilhanas` | Anavilhanas e Novo Airão | Brasil | entrada, mapa |  | **sim** |
| 125 | `sao-luis-maranhao` | São Luís do Maranhão | Brasil | entrada |  | **sim** |
| 126 | `jesuit-missions-of-the-guarani` | Missões Jesuíticas | Brasil, Argentina, Paraguai | entrada |  | **sim** |
| 127 | `petar-caves` | PETAR | Brasil | entrada, mapa |  | **sim** |
| 128 | `marajo-island` | Ilha de Marajó | Brasil | - |  |  |
| 129 | `colonia-del-sacramento` | Colônia do Sacramento | Uruguai | entrada |  | **sim** |
| 130 | `potosi-cerro-rico` | Potosí | Bolívia | entrada |  | **sim** |
| 131 | `kuelap-chachapoyas` | Kuélap e Chachapoyas | Peru | entrada |  | **sim** |
| 132 | `choquequirao` | Choquequirao | Peru | entrada |  | **sim** |
| 133 | `tiwanaku` | Tiwanaku | Bolívia | entrada |  | **sim** |
| 134 | `cueva-de-las-manos` | Cueva de las Manos | Argentina | entrada, mapa |  | **sim** |
| 135 | `cano-cristales` | Caño Cristales | Colômbia | - |  |  |
| 136 | `kaieteur-national-park` | Parque Nacional Kaieteur | Guiana | - |  |  |
| 137 | `cabo-polonio` | Parque Nacional Cabo Polonio | Uruguai | - |  |  |
| 138 | `juan-fernandez-islands` | Arquipélago Juan Fernández | Chile | entrada |  | **sim** |
| 139 | `chimborazo` | Chimborazo | Equador | mapa, laço |  | **sim** |
| 140 | `antigua-guatemala-and-lake-atitlan` | Antigua Guatemala e o lago Atitlán | Guatemala | entrada |  |  |
| 141 | `palenque` | Palenque | México | entrada |  |  |
| 142 | `monte-alban-oaxaca` | Monte Albán e Oaxaca | México | entrada |  | **sim** |
| 143 | `sac-actun` | Cenotes da Riviera Maya | México | mapa |  | **sim** |
| 144 | `barranca-del-cobre` | Barrancas del Cobre | México | - | cautela |  |
| 145 | `great-blue-hole` | Grande Buraco Azul | Belize | mapa |  | **sim** |
| 146 | `arenal-monteverde` | Arenal e Monteverde | Costa Rica | entrada, mapa |  | **sim** |
| 147 | `tortuguero-national-park` | Parque Nacional Tortuguero | Costa Rica | mapa |  | **sim** |
| 148 | `copan` | Copán | Honduras | - |  |  |
| 149 | `zona-colonial-santo-domingo` | Zona Colonial de Santo Domingo | República Dominicana | - |  |  |
| 150 | `mariposa-monarca` | Reserva da Biosfera da Mariposa-Monarca | México | mapa | cautela |  |
| 151 | `pitons-saint-lucia` | Pitons e Soufrière | Santa Lúcia | - |  |  |
| 152 | `el-yunque` | El Yunque | Porto Rico | - |  |  |
| 153 | `the-baths` | The Baths | Ilhas Virgens Britânicas | - |  |  |
| 154 | `bonaire-marine-park` | Parque Nacional Marinho de Bonaire | Países Baixos Caribenhos | mapa |  | **sim** |
| 155 | `stingray-city` | Stingray City | Ilhas Cayman | - |  |  |
| 156 | `amboseli-national-park` | Amboseli | Quênia | entrada |  |  |
| 157 | `garden-route-otter-trail` | Garden Route e Otter Trail | África do Sul | entrada |  | **sim** |
| 158 | `drakensberg` | Drakensberg | África do Sul | entrada, mapa |  | **sim** |
| 159 | `fish-river-canyon` | Fish River Canyon | Namíbia | entrada |  | **sim** |
| 160 | `skeleton-coast` | Costa dos Esqueletos | Namíbia | entrada, mapa |  | **sim** |
| 161 | `volcanoes-national-park` | Parque Nacional dos Vulcões | Ruanda | mapa |  |  |
| 162 | `mount-sinai-saint-catherine` | Monte Sinai e Santa Catarina | Egito | entrada |  |  |
| 163 | `great-zimbabwe` | Grande Zimbábue | Zimbábue | entrada |  | **sim** |
| 164 | `toubkal-national-park` | Parque Nacional de Toubkal | Marrocos | mapa |  | **sim** |
| 165 | `vallee-de-mai-nature-reserve` | Vallée de Mai | Seicheles | - |  |  |
| 166 | `le-morne-brabant` | Le Morne Brabant | Maurício | - |  |  |
| 167 | `tsingy-de-bemaraha-national-park` | Tsingy de Bemaraha | Madagascar | - |  |  |
| 168 | `lake-malawi-national-park` | Parque Nacional do Lago Malawi | Malaui | - |  |  |
| 169 | `bazaruto-archipelago-national-park` | Parque Nacional do Arquipélago de Bazaruto | Moçambique | - |  |  |
| 170 | `el-nido-palawan` | El Nido e Palawan | Filipinas | entrada |  | **sim** |
| 171 | `sapa-and-fansipan` | Sapa e Fansipan | Vietnã | entrada |  | **sim** |
| 172 | `jeju-hallasan` | Jeju e Hallasan | Coreia do Sul | entrada, mapa |  | **sim** |
| 173 | `ladakh` | Ladakh | Índia | entrada |  | **sim** |
| 174 | `hunza-valley` | Vale de Hunza | Paquistão | entrada |  |  |
| 175 | `kumano-kodo` | Kumano Kodo | Japão | entrada, mapa |  | **sim** |
| 176 | `macau` | Macau | Macau | entrada |  |  |
| 177 | `baa-atoll-hanifaru-bay` | Atol Baa e baía de Hanifaru | Maldivas | entrada |  | **sim** |
| 178 | `kazbegi-gergeti` | Kazbegi | Geórgia | entrada |  | **sim** |
| 179 | `gobekli-tepe` | Göbekli Tepe | Turquia | entrada |  | **sim** |
| 180 | `khao-sok-national-park` | Khao Sok | Tailândia | entrada |  | **sim** |
| 181 | `taroko-gorge` | Garganta de Taroko | Taiwan | entrada |  |  |
| 182 | `gobi-gurvansaikhan-national-park` | Gobi Gurvansaikhan | Mongólia | entrada |  | **sim** |
| 183 | `darvaza-gas-crater` | Darvaza | Turcomenistão | entrada |  |  |
| 184 | `jebel-shams` | Jebel Shams | Omã | entrada |  |  |
| 185 | `tubbataha-reefs-natural-park` | Recifes de Tubbataha | Filipinas | entrada, mapa |  |  |
| 186 | `cherrapunji` | Sohra (Cherrapunji) | Índia | - |  |  |
| 187 | `song-kul` | Song-Kul | Quirguistão | entrada |  | **sim** |
| 188 | `charyn-canyon` | Cânion Charyn | Cazaquistão | entrada |  | **sim** |
| 189 | `seoraksan-national-park` | Seoraksan | Coreia do Sul | entrada |  |  |
| 190 | `cradle-mountain-tasmania` | Cradle Mountain e Tasmânia | Austrália | entrada, mapa |  |  |
| 191 | `rock-islands-palau` | Ilhas Rochosas | Palau | entrada, mapa |  |  |
| 192 | `bikini-atoll` | Atol de Bikini | Ilhas Marshall | entrada, mapa |  |  |
| 193 | `aitutaki-lagoon` | Lagoa de Aitutaki | Ilhas Cook | entrada |  |  |
| 194 | `vavau-tonga` | Vavaʻu | Tonga | entrada, mapa |  |  |
| 195 | `to-sua-ocean-trench` | To Sua | Samoa | entrada |  |  |
| 196 | `nan-madol` | Nan Madol | Micronésia | entrada |  |  |
| 197 | `rock-of-gibraltar` | Rochedo de Gibraltar | Gibraltar | entrada, mapa |  |  |
| 198 | `durmitor-national-park` | Parque Nacional de Durmitor | Montenegro | entrada |  |  |
| 199 | `rila-national-park` | Rila | Bulgária | entrada |  |  |
| 200 | `jotunheimen-national-park` | Parque Nacional de Jotunheimen | Noruega | entrada |  |  |
| 201 | `bialowieza-national-park` | Parque Nacional de Białowieża | Polônia | entrada, mapa |  |  |
| 202 | `skellig-michael` | Skellig Michael | Irlanda | entrada |  |  |
| 203 | `ben-nevis` | Ben Nevis | Reino Unido | entrada |  |  |
| 204 | `lanse-aux-meadows` | L’Anse aux Meadows | Canadá | entrada |  |  |
| 205 | `klondike-chilkoot-trail` | Klondike e a Chilkoot Trail | Canadá, Estados Unidos | entrada |  |  |
| 206 | `ordesa-y-monte-perdido-national-park` | Parque Nacional de Ordesa e Monte Perdido | Espanha | entrada |  |  |
| 207 | `swiss-national-park` | Parque Nacional Suíço | Suíça | entrada |  |  |
| 208 | `abisko-national-park` | Parque Nacional de Abisko | Suécia | entrada, mapa |  |  |
| 209 | `grytviken` | Grytviken | Ilhas Geórgia do Sul e Sandwich do Sul | mapa |  |  |
| 210 | `volunteer-point` | Volunteer Point | Ilhas Malvinas | mapa |  |  |
| 211 | `scott-shackleton-huts-ross-island` | Cabanas de Scott e Shackleton | Antártida | entrada, mapa |  |  |
| 212 | `pico-de-orizaba` | Pico de Orizaba (Citlaltépetl) | México | mapa |  |  |
| 213 | `iztaccihuatl-popocatepetl` | Parque Nacional Iztaccíhuatl-Popocatépetl | México | mapa |  |  |
| 214 | `sotano-de-las-golondrinas` | Sótano de las Golondrinas | México | mapa |  |  |
| 215 | `laguna-san-ignacio` | Laguna San Ignacio | México | mapa |  |  |
| 216 | `alps-of-albania-national-park` | Alpes albaneses | Albânia | entrada |  |  |
| 217 | `curonian-spit-national-park` | Istmo da Curlândia | Lituânia | entrada |  |  |
| 218 | `bohemian-switzerland-national-park` | Parque Nacional da Suíça Boêmia | Tchéquia | entrada |  |  |
| 219 | `slovak-paradise-national-park` | Paraíso Eslovaco | Eslováquia | entrada |  |  |
| 220 | `vanoise-national-park` | Vanoise | França | entrada |  |  |
| 221 | `mons-klint` | Møns Klint | Dinamarca | entrada |  |  |
| 222 | `sundarbans-bangladesh` | Sundarbans | Bangladesh | entrada |  |  |
| 223 | `trunk-bay` | Trunk Bay | Ilhas Virgens Americanas | - |  |  |
| 224 | `grace-bay` | Grace Bay | Ilhas Turcas e Caicos | - |  |  |
| 225 | `horseshoe-bay-bermuda` | Horseshoe Bay | Bermudas | entrada |  |  |
| 226 | `ometepe` | Ilha de Ometepe | Nicarágua | - |  |  |
| 227 | `santa-ana-volcano` | Vulcão de Santa Ana | El Salvador | - |  |  |
| 228 | `dwejra-gozo` | Dwejra | Malta | entrada |  |  |
| 229 | `nelsons-dockyard` | Nelson’s Dockyard | Antígua e Barbuda | - |  |  |
| 230 | `brimstone-hill-fortress` | Fortaleza de Brimstone Hill | São Cristóvão e Névis | - |  |  |
| 231 | `pico-do-fogo` | Pico do Fogo | Cabo Verde | - |  |  |
| 232 | `saint-helena-island` | Ilha de Santa Helena | Santa Helena | - |  |  |
| 233 | `ganvie` | Ganvié | Benin | - |  |  |
| 234 | `lake-assal` | Lago Assal | Djibuti | - |  |  |
| 235 | `kong-lor-cave` | Caverna de Kong Lor | Laos | entrada |  |  |
| 236 | `phnom-kulen` | Phnom Kulen | Camboja | entrada |  |  |
| 237 | `gobustan-mud-volcanoes` | Vulcões de lama de Gobustan | Azerbaijão | entrada |  |  |
| 238 | `akamas-peninsula` | Península de Akamas | Chipre | entrada |  |  |
| 239 | `hong-kong-geopark-sharp-island` | Sharp Island | Hong Kong | entrada |  |  |
| 240 | `port-royal` | Port Royal e Blue Mountains | Jamaica | - |  |  |
| 241 | `boiling-lake` | Boiling Lake | Dominica | - |  |  |
| 242 | `montagne-pelee` | Montagne Pelée | Martinica | - |  |  |
| 243 | `la-soufriere-guadeloupe` | La Soufrière (Guadalupe) | Guadalupe | - |  |  |
| 244 | `saint-barthelemy` | São Bartolomeu (Saint-Barthélemy) | São Bartolomeu | - |  |  |
| 245 | `soufriere-hills-montserrat` | Soufrière Hills e Plymouth | Montserrat | - |  |  |
| 246 | `saba` | Saba | Países Baixos Caribenhos | - |  |  |
| 247 | `mount-titano-three-towers` | Monte Titano e as Três Torres | San Marino | entrada |  |  |
| 248 | `retezat-national-park` | Parque Nacional Retezat | Romênia | entrada |  |  |
| 249 | `sutjeska-national-park` | Sutjeska | Bósnia e Herzegovina | entrada |  |  |
| 250 | `orheiul-vechi` | Orheiul Vechi | Moldávia | entrada |  |  |
| 251 | `mullerthal-trail` | Mullerthal Trail | Luxemburgo | entrada |  |  |
| 252 | `jebel-jais` | Jebel Jais | Emirados Árabes Unidos | entrada |  |  |
| 253 | `mount-aragats` | Monte Aragats | Armênia | entrada |  |  |
| 254 | `asmara` | Asmara | Eritreia | - | cautela |  |
| 255 | `maletsunyane-falls` | Cachoeira de Maletsunyane | Lesoto | - |  |  |
| 256 | `kalandula-falls` | Quedas de Kalandula | Angola | - |  |  |
| 257 | `loango-national-park` | Parque Nacional de Loango | Gabão | - |  |  |
| 258 | `bijagos-archipelago` | Arquipélago dos Bijagós | Guiné-Bissau | - |  |  |
| 259 | `banc-d-arguin-national-park` | Parque Nacional do Banc d’Arguin | Mauritânia | - |  |  |
| 260 | `la-soufriere-and-tobago-cays` | La Soufrière e Tobago Cays | São Vicente e Granadinas | - |  |  |
| 261 | `molinere-and-grand-etang` | Esculturas de Molinere e Grand Etang | Granada | - |  |  |
| 262 | `harrisons-cave` | Harrison’s Cave | Barbados | - |  |  |
| 263 | `san-salvador-island` | Ilha de San Salvador | Bahamas | - |  |  |
| 264 | `pitch-lake-caroni` | Pitch Lake e Caroni | Trinidad e Tobago | - |  |  |
| 265 | `arikok` | Parque Nacional Arikok | Aruba | - |  |  |
| 266 | `christoffelpark` | Parque Nacional Christoffel | Curaçao | - |  |  |
| 267 | `tintamarre` | Ilha de Tintamarre (São Martinho) | São Martinho | - |  |  |
| 268 | `shoal-bay-anguilla` | Shoal Bay (Anguilla) | Anguila | - |  |  |
| 269 | `denman-glacier` | Cânion da Geleira Denman | Antártida | - |  |  |
| 270 | `la-rinconada` | La Rinconada | Peru | - |  |  |
| 271 | `sint-eustatius` | Sint Eustatius | Países Baixos Caribenhos | - |  |  |
| 272 | `sint-maarten` | Sint Maarten | Sint Maarten | - |  |  |
| 273 | `defensores-del-chaco-national-park` | Parque Nacional Defensores del Chaco | Paraguai | - |  |  |
| 274 | `central-suriname-nature-reserve` | Reserva Natural do Suriname Central | Suriname | - |  |  |
| 275 | `kaw-roura-marshland` | Reserva Natural dos Pântanos de Kaw-Roura | Guiana Francesa | - |  |  |
| 276 | `kakum-national-park` | Parque Nacional de Kakum | Gana | - |  |  |
| 277 | `ichkeul-national-park` | Parque Nacional de Ichkeul | Tunísia | - |  |  |
| 278 | `djoudj-national-bird-sanctuary` | Parque Nacional das Aves do Djoudj | Senegal | - |  |  |
| 279 | `mlilwane-wildlife-sanctuary` | Santuário de Vida Selvagem de Mlilwane | Essuatíni | - |  |  |
| 280 | `tai-national-park` | Parque Nacional de Taï | Costa do Marfim | - | cautela |  |
| 281 | `pico-cao-grande` | Pico Cão Grande | São Tomé e Príncipe | - |  |  |
| 282 | `mount-karthala` | Karthala | Comores | - |  |  |
| 283 | `outamba-kilimi-national-park` | Parque Nacional de Outamba-Kilimi | Serra Leoa | - |  |  |
| 284 | `robertsport` | Robertsport | Libéria | - |  |  |
| 285 | `abuko-nature-reserve` | Reserva Natural de Abuko | Gâmbia | - |  |  |
| 286 | `pico-basile` | Pico Basilé | Guiné Equatorial | - |  |  |
| 287 | `odzala-kokoua-national-park` | Parque Nacional de Odzala-Kokoua | República do Congo | - |  |  |
| 288 | `fouta-djallon` | Futa Jalom (Fouta Djallon) | Guiné | - |  |  |
| 289 | `mayotte` | Mayotte | Mayotte | - |  |  |
| 290 | `madriu-perafita-claror-valley` | Vale do Madriu | Andorra | entrada |  |  |
| 291 | `high-fens` | Hautes Fagnes | Bélgica | entrada |  |  |
| 292 | `lahemaa-national-park` | Lahemaa | Estônia | entrada |  |  |
| 293 | `oulanka-national-park` | Oulanka | Finlândia | entrada |  |  |
| 294 | `aggtelek-national-park` | Aggtelek | Hungria | entrada |  |  |
| 295 | `bjeshket-e-nemuna-national-park` | Bjeshkët e Nemuna | Kosovo | entrada |  |  |
| 296 | `gauja-national-park` | Gauja | Letônia | entrada |  |  |
| 297 | `furstensteig` | Fürstensteig | Liechtenstein | entrada |  |  |
| 298 | `galicica-national-park` | Galičica | Macedônia do Norte | entrada |  |  |
| 299 | `larvotto-marine-reserve` | Reserva Marinha do Larvotto | Mônaco | entrada |  |  |
| 300 | `schiermonnikoog-national-park` | Parque Nacional de Schiermonnikoog | Países Baixos | entrada |  |  |
| 301 | `tara-national-park-serbia` | Parque Nacional Tara | Sérvia | entrada, mapa |  |  |
| 302 | `ulu-temburong-national-park` | Ulu Temburong | Brunei | entrada |  |  |
| 303 | `karakul-lake-tajikistan` | Lago Karakul | Tadjiquistão | entrada |  |  |
| 304 | `khor-al-adaid` | Khor Al Adaid | Catar | entrada |  |  |
| 305 | `jaco-island` | Ilha de Jaco | Timor-Leste | entrada |  |  |
| 306 | `sungei-buloh-wetland-reserve` | Sungei Buloh | Singapura | entrada |  |  |
| 307 | `chimgan-mountains` | Montanhas de Chimgan | Uzbequistão | entrada |  |  |
| 308 | `failaka-island` | Ilha de Failaka | Kuwait | entrada |  |  |
| 309 | `bouma-national-heritage-park` | Parque Bouma | Fiji | entrada |  |  |
| 310 | `tavurvur-rabaul` | Tavurvur | Papua-Nova Guiné | entrada |  |  |
| 311 | `marovo-lagoon` | Lagoa de Marovo | Ilhas Salomão | entrada |  |  |
| 312 | `muharraq-pearling-path` | Caminho das Pérolas | Barein | entrada |  |  |
| 313 | `kiritimati` | Kiritimati | Quiribati | entrada |  |  |
| 314 | `funafuti` | Funafuti | Tuvalu | entrada |  |  |
| 315 | `anibare-bay` | Baía de Anibare | Nauru | entrada |  |  |
| 316 | `togo-chasm-niue` | Togo Chasm | Niue | entrada |  |  |
| 317 | `ofu-beach-american-samoa` | Praia de Ofu | Samoa Americana | entrada |  |  |
| 318 | `ritidian-point-guam` | Ritidian Point | Guam | entrada |  |  |
| 319 | `forbidden-island-saipan` | Forbidden Island | Ilhas Marianas do Norte | entrada |  |  |
| 320 | `kingston-norfolk-island` | Kingston | Ilha Norfolk | entrada |  |  |
| 321 | `lake-lalolalo-wallis` | Lago Lalolalo | Wallis e Futuna | entrada |  |  |
| 322 | `bounty-bay-pitcairn` | Bounty Bay | Ilhas Pitcairn | entrada, mapa |  |  |
| 323 | `ile-aux-marins` | Île aux Marins | São Pedro e Miquelão | entrada |  |  |
| 324 | `calf-of-man` | Calf of Man | Ilha de Man | entrada |  |  |
| 325 | `la-corbiere-jersey` | La Corbière | Jersey | entrada |  |  |
| 326 | `la-coupee-sark` | La Coupée | Guernsey | entrada |  |  |
| 327 | `kokar-aland` | Kökar | Ilhas Aland | entrada |  |  |
| 328 | `socotra` | Socotra | Iêmen | entrada | não viaje |  |
| 329 | `lake-baikal` | Lago Baikal | Rússia | - | não viaje |  |
| 330 | `lalibela` | Lalibela | Etiópia | entrada | não viaje |  |
| 331 | `inle-lake` | Lago Inle | Mianmar | entrada | não viaje |  |
| 332 | `mount-roraima` | Monte Roraima | Brasil, Venezuela, Guiana | entrada, mapa | não viaje |  |
| 333 | `palmyra` | Palmira | Síria | entrada | não viaje |  |
| 334 | `kamchatka-volcanoes` | Kamchatka | Rússia | entrada | não viaje |  |
| 335 | `simien-mountains` | Montanhas Simien | Etiópia | entrada, mapa | não viaje |  |
| 336 | `rwenzori-mountains` | Montanhas Rwenzori | Uganda | entrada | não viaje |  |
| 337 | `qadisha-valley` | Vale de Qadisha | Líbano | entrada | não viaje |  |
| 338 | `altai-mountains-belukha` | Montes Altai e Belukha | Rússia | entrada | não viaje |  |
| 339 | `citadelle-laferriere` | Citadelle Laferrière | Haiti | - | não viaje |  |
| 340 | `tassili-n-ajjer-national-park` | Tassili n'Ajjer | Argélia | - | não viaje |  |
| 341 | `band-e-amir-national-park` | Parque Nacional de Band-e Amir | Afeganistão | entrada | não viaje |  |
| 342 | `lena-pillars` | Pilares de Lena | Rússia | entrada | não viaje |  |
| 343 | `kizhi-island-karelia` | Kizhi | Rússia | entrada | não viaje |  |
| 344 | `belovezhskaya-pushcha-national-park` | Belovezhskaya Pushcha | Bielorrússia | entrada | não viaje |  |
| 345 | `libya` | Líbia | Líbia | - | não viaje |  |
| 346 | `sudan` | Sudão | Sudão | - | não viaje |  |
| 347 | `mali` | Mali | Mali | - | não viaje |  |
| 348 | `lut-desert` | Deserto de Lut | Irã | - | não viaje |  |
| 349 | `kola-superdeep-borehole` | Poço Superprofundo de Kola | Rússia | - | não viaje |  |
| 350 | `koutammakou` | Koutammakou | Togo, Benin | - | não viaje |  |
| 351 | `rusizi-national-park` | Parque Nacional de Rusizi | Burundi | - | não viaje |  |
| 352 | `somalia` | Somália | Somália | - | não viaje |  |
| 353 | `south-sudan` | Sudão do Sul | Sudão do Sul | - | não viaje |  |
| 354 | `niger` | Níger | Níger | - | não viaje |  |
| 355 | `burkina-faso` | Burkina Faso | Burquina Faso | - | não viaje |  |
| 356 | `central-african-republic` | República Centro-Africana | República Centro-Africana | - | não viaje |  |
| 357 | `chad` | Chade | Chade | - | não viaje |  |
| 358 | `nigeria` | Nigéria | Nigéria | - | não viaje |  |
| 359 | `cameroon` | Camarões | Camarões | mapa | não viaje |  |
| 360 | `western-sahara` | Saara Ocidental | Saara Ocidental | - | não viaje |  |
| 361 | `carpathian-national-nature-park` | Parque Nacional dos Cárpatos e Hoverla | Ucrânia | entrada | não viaje |  |
| 362 | `putorana-plateau` | Planalto de Putorana | Rússia | entrada | não viaje |  |
| 363 | `mesopotamian-marshes` | Pântanos da Mesopotâmia | Iraque | entrada | não viaje |  |
| 364 | `mount-paektu` | Monte Paektu | Coreia do Norte | entrada | não viaje |  |

## Fotos dos exploradores da WAS que já estão no site (decisão do Alberto, 26/12, 17h59)
Valem as fotos de qualquer explorador da WAS, com prioridade sobre o Commons quando o lugar é certo. Levantadas nas galerias, nos perfis, na Rota Polar, em O Salto e em "Uma foto, uma história". O crédito está copiado como aparece hoje.

**Resultado: nenhuma é, com certeza, de um dos 248 guias de 1 foto. Mas há fotos para 12 guias que hoje mostram só fotos de outras pessoas.** Uma exceção no site: `aconcagua`, que já usa 5 do Alberto.

| Guia | Fotos hoje | Fotos dos exploradores | Crédito como está | O lugar vem de |
|---|---|---|---|---|
| **svalbard** | 5, todas do Commons | `_MG_0565` (gelo e montanha ao pôr do sol), `_MG_6417` (fiorde), `_MG_9010` (veleiro e iceberg), `Alexandre.Socci_Svalbard-0606` (geleira ao entardecer), `salto-ursos` (urso-polar) | Fotos: Alexandre Socci / WAS | galeria "Svalbard"; legenda no perfil |
| **salar-de-uyuni** | 4, todas do Commons | `aa_20170531_175159` (hexágonos), `aa_20170604_060204` (Via Láctea), `aa_20170603_124603` e `_130637` (cactos), `aa_20170603_174911` (sol baixo), `aa_20170531_151512` (duas pessoas ao longe) | Fotos: Alberto Andrich / WAS | galeria "Salar de Uyuni" |
| **bonito** | 5, todas do Commons | `Ruver Bandeira (2400px) 01` a `08`: mergulho no Abismo Anhumas | Fotos: Ruver Bandeira / WAS | galeria "Abismo Anhumas", a 23 km do centro de Bonito |
| **los-glaciares-national-park** | 8 ou mais, do Commons | `4V0A9903`: Fitz Roy ao amanhecer, com reflexo | Valter Patrial / WAS | "Uma Manhã Especial", com o lugar escrito |
| **pantanal-matogrossense-national-park** | 8 ou mais, do Commons | 8 de onça-pintada (`4V0A5216`, `5320`, `5627`, `6026`, `6037`, `6188`, `6284`, `9410`) | Fotos: Valter Patrial / WAS | galeria "Onça-pintada". Diz Pantanal, não diz dentro do parque: o alt também não pode dizer |
| **northwest-passage** | 8 ou mais, do Commons | `rp-arctic-bay` (paredões perto de Arctic Bay), `rp-gelo`, `rp-belugas` | Foto: Igor Bely / WAS / Rota Polar | legenda, com data |
| | | `rp-tuk` (barco no cais de Tuktoyaktuk) | Foto: Alexandre Socci / WAS / Rota Polar | legenda, com data |
| **kilauea** | 8 ou mais, do Commons | `AleSocci-GreenPixel_Kayak_13-3939`: caiaque junto da lava | Alexandre Socci / WAS | "Caiaque vs Lava". **Risco:** convida a chegar perto da lava. Só com aviso, ou não usar |
| **fernando-de-noronha-marine-national-park** | 8 ou mais, do Commons | `Ruver Bandeira DSC_2003`: arco de Pedras Secas | Ruver Bandeira / WAS | "O Arco de Pedras Secas" |
| **santorini-volcano** | 7, do Commons | `aa_20140129_145035` (vila na falésia), `_145501` (sol na caldeira), `aa_20140130_125158` (casas brancas), `_140355` (farol) | Fotos: Alberto Andrich / WAS | galeria "Santorini", já ligada ao guia |
| **jalapao-state-park** | 8 ou mais, do Commons | `aa_20160307_093053` e `aa_20180501_092218` (fervedouros), `aa_20180502_171347` (vereda), `aa_20180502_174626` (rio e areia), `aa_20180504_123607` (cachoeira) | Fotos: Alberto Andrich / WAS | galeria "Jalapão", já ligada ao guia |
| **quebrada-de-humahuaca, pyramids-of-giza** | 5 e 5, do Commons | `23 Humauaca, Argentina, 2006` e `14_Giza, Egito, 2008`: a bicicleta dele no lugar | Fotos: Arthur Simões / WAS | nome do arquivo na galeria "Pedal pelo Mundo". Bonitas como história; mostram pouco do destino |

São 12 guias (a última linha junta dois). As cópias de 1600 px já estão em `v1/leves/`.

**Não usar, ou perguntar antes**
- **Lugar incerto:** galeria "Mundo azul" e as outras 7 da "Patagônia", do Valter (parecem o Perito Moreno e o Fitz Roy, mas nada no texto diz); Atacama, Titicaca e Wadi Rum do Arthur (o arquivo diz o lugar, a foto quase não mostra). Perguntar aos autores.
- **Sem guia do lugar:** Iacútia, Corredor de Wakhan e Manguistau (Roy Rudnick e Michelle Weiss); Bahamas (Socci). `lena-pillars`, `band-e-amir` e `san-salvador-island` são outros lugares dos mesmos países.
- **Crianças e rostos:** as famílias do Wakhan, os homens do Punjab e de Lahore, as duas meninas do Alberto (`aa_20170606_155532`).
- **Autor em dúvida:** fotos em que o próprio Arthur, Roy ou Michelle aparecem. O crédito da galeria é deles, mas outra pessoa pode ter apertado o botão. O perfil do Guilherme Kodja tem fotos sem autor na legenda (várias "de outra região, para ilustrar"): **não são prova de que são dele**.
- **Guilherme Kodja, Beto Pandiani e Marco Brotto:** não achei no repositório foto de lugar creditada a eles. Pedir.
- **Dois créditos para a mesma foto:** as da Rota Polar saem "Igor Bely / WAS / Rota Polar" nos perfis e "Igor Bely / Rota Polar" em textos mais antigos. Não mudei nenhum; confirmar qual vale.

**Até onde fui:** galerias lidas do CMS em 26/12, 12h16 UTC; legendas nos backups e filas do repositório. Uma reportagem que não tenha cópia aqui ficou de fora.

## Os que têm 3 ou mais

**3 fotos (3):** peruacu-caves, preikestolen, saqqara

**4 fotos (19):** atacama-desert, great-smoky-mountains-appalachian-trail, ha-long-bay, kgari, lhasa-potala-palace, lund-route-lagoa-santa, mesa-verde-national-park, mont-blanc-chamonix, nazca-lines, paro-taktsang-tigers-nest, rapa-nui-easter-island, route-66, rovaniemi-finnish-lapland, salar-de-uyuni, stonehenge, taj-mahal-agra, teotihuacan, venice, xian-terracotta-army

**5 fotos (96):** abu-simbel, acropolis-of-athens, alhambra-granada, angkor, antelope-canyon-horseshoe-bend, aoraki-mount-cook, arches-canyonlands-moab, ayutthaya-and-sukhothai, bariloche-nahuel-huapi, bay-of-kotor, belem-lisbon-and-sagres, bonito, borobudur-merapi, bryce-canyon-national-park, caminito-del-rey, camino-de-santiago, cartagena-de-indias, chichen-itza-and-yucatan-cenotes, cinque-terre, cliffs-of-moher, colca-canyon, colosseum-ancient-rome, cusco-sacred-valley, death-valley, delphi-and-olympia, dubrovnik, everglades-national-park, fez-medina, geirangerfjord, giants-causeway, glacier-national-park-montana, glencoe-scottish-highlands, grand-teton-national-park, great-wall-of-china-beijing, hadrians-wall, huascaran-cordillera-blanca, ilha-grande, isle-of-skye, istanbul, jasper-national-park, jungfrau-lauterbrunnen, kathmandu-valley, killarney-national-park, knossos-minoan-crete, kyoto-nara, lake-district-national-park, lake-titicaca, landmannalaugar-laugavegur, lofoten-islands, luang-prabang, luxor-valley-of-the-kings, machu-picchu, marrakech-high-atlas, masai-mara-national-reserve, matterhorn-zermatt, merzouga-erg-chebbi, meteora, mont-saint-michel, monument-valley, mount-fuji, mulafossur-gasadalur, na-pali-coast, ngorongoro-crater, niagara-falls, nordkapp-north-cape, okavango-delta, olympic-national-park, ouro-preto-estrada-real, pamukkale, paraty-gold-trail, petra, picos-de-europa-national-park, pompeii, pyramids-of-giza, quebrada-de-humahuaca, rocky-mountain-national-park, samaria-gorge, samarkand-bukhara-khiva, saxon-switzerland-national-park, sequoia-kings-canyon, sognefjord, sossusvlei-deadvlei, st-peters-dome-vatican, svalbard, tayrona-ciudad-perdida, tikal, tongariro-alpine-crossing, transylvania, tre-cime-di-lavaredo-dolomites, triglav-national-park, trolltunga, varanasi, vezere-valley-lascaux, victoria-falls, zanzibar, zion-national-park

**6 fotos (4):** hekla, mount-teide, piton-de-la-fournaise, serra-dos-orgaos-national-park

**7 fotos (20):** abrolhos-marine-national-park, aparados-da-serra-national-park, caparao-national-park, chapada-dos-guimaraes-national-park, churchill-manitoba, cumberland-gap-national-historical-park, emas-national-park, ephesus, fimmvorduhals-eyjafjallajokull, jericoacoara-national-park, madeira-levadas-and-peaks, mount-rinjani, pico-da-neblina-national-park, sakurajima, santorini-volcano, serra-da-canastra-national-park, serra-do-cipo-national-park, stromboli, tijuca-national-park, valdes-peninsula

**8 ou mais fotos (113):** aconcagua, alaska, aleutian-islands, annapurna-i, antarctic-peninsula, azores, bali, banff-national-park, bering-strait, blue-grotto-capri, broad-peak, bwindi-mountain-gorillas, canaima-national-park, cape-chelyuskin, cape-horn, cape-town, cappadocia-hot-air-balloons, carlsbad-caverns, carstensz-pyramid, caves-of-drach, chapada-diamantina-national-park, chapada-dos-veadeiros-national-park, cho-oyu, corcovado-national-park, denali-national-park-and-preserve, dhaulagiri, drake-passage, eisriesenwelt, erta-ale, etosha-national-park, fernando-de-noronha-marine-national-park, fiordland-national-park, frasassi-caves, galapagos-national-park, gasherbrum-i, grand-canyon-national-park, great-barrier-reef-marine-park, gunung-mulu-national-park, hang-son-doong, iguazu-national-park, itatiaia-national-park, jalapao-state-park, k2, kakadu-national-park, kangchenjunga, kawah-ijen, kaziranga-national-park, kilauea, kilimanjaro-national-park, komodo-national-park, krakatoa, kruger-national-park, lencois-maranhenses-national-park, lhotse, los-glaciares-national-park, makalu, mammoth-cave, manaslu, manu-national-park, marquesas-islands, milford-track, moremi-game-reserve, mount-bromo, mount-elbrus, mount-etna, mount-everest, mount-kosciuszko, mount-nyiragongo, mount-pico, mount-vesuvius, mount-yasur, murmansk, nanga-parbat, new-caledonia, northeast-greenland-national-park, northeast-passage, northwest-passage, ojos-del-salado, ol-doinyo-lengai, panama-canal, pantanal-matogrossense-national-park, plitvice-lakes-national-park, port-lockroy, postojna-cave, raja-ampat, sagarmatha-national-park, salvador, sarek-national-park, serengeti-national-park, serra-da-capivara-national-park, skocjan-caves, sri-lanka, ss-thistlegorm, suez-canal, tahiti, timanfaya-national-park, torres-del-paine-national-park, torres-strait, uluru-kata-tjuta-national-park, ushuaia, utqiagvik, vatnajokull-national-park, vernadsky-station, villarrica-volcano, vinson-massif, virunga-national-park, wadi-rum-protected-area, waitomo-caves, wrangel-island, yellowstone-national-park, yemen, yosemite-national-park, zhangjiajie-national-forest-park

## Refazer a conta
```
python3 -c "import json,glob,collections as c; F={}; [F.update(json.load(open(p))) for p in glob.glob('v1/mapa-aventura/guias/fotos/pt-*.json')]; print(sorted(c.Counter(map(len,F.values())).items()))"
```
