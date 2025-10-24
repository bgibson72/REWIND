<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Rewind - Complete Navigation Map</title>
    <style>
        body {
            margin: 0;
            padding: 20px;
            font-family: 'Courier New', monospace;
            background: #2a2a2a;
            color: #e0e0e0;
            overflow-x: auto;
        }
        h1 {
            text-align: center;
            color: #ff6b6b;
            font-size: 2em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        }
        .subtitle {
            text-align: center;
            color: #888;
            margin-bottom: 30px;
            font-size: 0.9em;
        }
        .map-container {
            position: relative;
            min-width: 1600px;
            min-height: 1000px;
            background: #1a1a1a;
            border: 3px solid #444;
            border-radius: 8px;
            margin: 0 auto;
            padding: 40px;
        }
        .location {
            position: absolute;
            background: #333;
            border: 3px solid #555;
            border-radius: 8px;
            padding: 12px 16px;
            cursor: pointer;
            transition: all 0.3s ease;
            min-width: 130px;
            text-align: center;
            box-shadow: 0 2px 8px rgba(0,0,0,0.3);
        }
        .location:hover {
            background: #404040;
            border-color: #ff6b6b;
            transform: scale(1.05);
            box-shadow: 0 4px 12px rgba(255, 107, 107, 0.4);
            z-index: 100;
        }
        .location.hub {
            border: 4px solid #ff6b6b;
            background: #3a1a1a;
            font-size: 1.1em;
            min-width: 180px;
            box-shadow: 0 0 20px rgba(255, 107, 107, 0.3);
        }
        .location.transitional {
            border-color: #9c27b0;
            background: #2a1a2a;
            font-style: italic;
            font-size: 0.9em;
        }
        .location.critical {
            border-color: #ff6b6b;
            background: #2a1a1a;
        }
        .location.high {
            border-color: #ffa500;
            background: #2a2210;
        }
        .location.medium {
            border-color: #4a9eff;
            background: #1a1a2a;
        }
        .location.low {
            border-color: #888;
        }
        .location-title {
            font-weight: bold;
            color: #fff;
            margin-bottom: 4px;
            font-size: 0.95em;
        }
        .location-type {
            font-size: 0.7em;
            color: #888;
        }
        
        svg {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 1;
        }
        .location {
            z-index: 10;
        }
        
        .legend {
            position: absolute;
            top: 20px;
            right: 20px;
            background: #1a1a1a;
            border: 2px solid #444;
            border-radius: 6px;
            padding: 15px;
            min-width: 220px;
        }
        .legend-title {
            font-weight: bold;
            color: #ff6b6b;
            margin-bottom: 10px;
            font-size: 0.95em;
        }
        .legend-section {
            margin-bottom: 12px;
            padding-bottom: 8px;
            border-bottom: 1px solid #333;
        }
        .legend-section:last-child {
            border-bottom: none;
        }
        .legend-item {
            margin-bottom: 6px;
            font-size: 0.8em;
            display: flex;
            align-items: center;
        }
        .legend-line {
            width: 30px;
            height: 2px;
            margin-right: 10px;
            flex-shrink: 0;
        }
        .legend-line.walk {
            background: #4caf50;
        }
        .legend-line.door {
            background: #ff9800;
        }
        .legend-line.drive {
            background: #e91e63;
        }
        .legend-line.fasttravel {
            background: #2196f3;
            border-top: 2px dashed #2196f3;
            background: none;
        }
        .legend-color {
            display: inline-block;
            width: 16px;
            height: 16px;
            border-radius: 3px;
            margin-right: 8px;
            border: 2px solid #555;
        }
        
        .compass {
            position: absolute;
            bottom: 20px;
            right: 20px;
            width: 80px;
            height: 80px;
            border: 2px solid #666;
            border-radius: 50%;
            background: #1a1a1a;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.8em;
        }
        .compass-inner {
            position: relative;
            width: 60px;
            height: 60px;
        }
        .compass-label {
            position: absolute;
            font-weight: bold;
        }
        .compass-label.n { top: 0; left: 50%; transform: translateX(-50%); color: #ff6b6b; }
        .compass-label.e { right: 0; top: 50%; transform: translateY(-50%); }
        .compass-label.s { bottom: 0; left: 50%; transform: translateX(-50%); }
        .compass-label.w { left: 0; top: 50%; transform: translateY(-50%); }
        
        .zone-label {
            position: absolute;
            font-size: 0.85em;
            color: #666;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 2px;
        }
    </style>
</head>
<body>
    <h1>🎬 REWIND - Complete Navigation Map 🎬</h1>
    <div class="subtitle">All Screens & Connections Including Transitional Areas</div>
    
    <div class="map-container">
        <svg id="connections"></svg>
        
        <!-- ZONE LABELS -->
        <div class="zone-label" style="left: 200px; top: 50px;">Walking Distance</div>
        <div class="zone-label" style="left: 1100px; top: 50px;">Downtown (Drive)</div>
        <div class="zone-label" style="left: 1100px; top: 600px;">Residential (Drive)</div>
        
        <!-- MAIN HUB -->
        <div class="location hub" style="left: 680px; top: 400px;">
            <div class="location-title">RAY'S REWIND</div>
            <div class="location-title">Main Floor</div>
            <div class="location-type">Central Hub</div>
        </div>
        
        <!-- WALKING CONNECTIONS - WEST -->
        <div class="location transitional" style="left: 520px; top: 400px;">
            <div class="location-title">Main Street 1</div>
            <div class="location-type">Record Store Area</div>
        </div>
        
        <div class="location transitional" style="left: 360px; top: 400px;">
            <div class="location-title">Main Street 2</div>
            <div class="location-type">Shopping District</div>
        </div>
        
        <div class="location low" style="left: 200px; top: 400px;">
            <div class="location-title">Blockbuster</div>
            <div class="location-type">Rival Store</div>
        </div>
        
        <!-- WALKING CONNECTIONS - NORTH -->
        <div class="location transitional" style="left: 680px; top: 280px;">
            <div class="location-title">Side Street</div>
            <div class="location-type">Alley/Stairs</div>
        </div>
        
        <div class="location high" style="left: 680px; top: 160px;">
            <div class="location-title">Tony's Apartment</div>
            <div class="location-type">Above Laundromat</div>
        </div>
        
        <!-- DOOR CONNECTION - EAST -->
        <div class="location critical" style="left: 880px; top: 400px;">
            <div class="location-title">Back Office</div>
            <div class="location-type">Through Door</div>
        </div>
        
        <!-- DOWNTOWN LOCATIONS (SHORT DRIVE) -->
        <div class="location high" style="left: 1100px; top: 150px;">
            <div class="location-title">Public Library</div>
            <div class="location-type">5 min drive</div>
        </div>
        
        <div class="location medium" style="left: 1100px; top: 250px;">
            <div class="location-title">Police Station</div>
            <div class="location-type">5 min drive</div>
        </div>
        
        <div class="location medium" style="left: 1100px; top: 350px;">
            <div class="location-title">Morrison Dev</div>
            <div class="location-type">5 min drive</div>
        </div>
        
        <div class="location low" style="left: 1100px; top: 450px;">
            <div class="location-title">The Bar</div>
            <div class="location-type">5 min drive</div>
        </div>
        
        <!-- RESIDENTIAL LOCATIONS (MEDIUM DRIVE) -->
        <div class="location high" style="left: 1300px; top: 650px;">
            <div class="location-title">247 Pinewood Dr</div>
            <div class="location-type">10 min drive</div>
        </div>
        
        <div class="location low" style="left: 1300px; top: 750px;">
            <div class="location-title">Childhood Area</div>
            <div class="location-type">10 min drive</div>
        </div>
        
        <div class="location low" style="left: 1100px; top: 700px;">
            <div class="location-title">Linda's House</div>
            <div class="location-type">10 min drive</div>
        </div>
        
        <!-- EDGE OF TOWN (LONG DRIVE) -->
        <div class="location medium" style="left: 1300px; top: 150px;">
            <div class="location-title">Cemetery</div>
            <div class="location-type">15 min drive</div>
        </div>
        
        <!-- LEGEND -->
        <div class="legend">
            <div class="legend-title">NAVIGATION TYPES</div>
            
            <div class="legend-section">
                <div style="font-size: 0.75em; color: #aaa; margin-bottom: 6px;">Travel Methods:</div>
                <div class="legend-item">
                    <div class="legend-line walk"></div>
                    <span>Walk (Explorable)</span>
                </div>
                <div class="legend-item">
                    <div class="legend-line door"></div>
                    <span>Door (Same Building)</span>
                </div>
                <div class="legend-item">
                    <div class="legend-line drive"></div>
                    <span>Drive (Cutscene)</span>
                </div>
                <div class="legend-item">
                    <div class="legend-line fasttravel"></div>
                    <span>Fast Travel (Map)</span>
                </div>
            </div>
            
            <div class="legend-section">
                <div style="font-size: 0.75em; color: #aaa; margin-bottom: 6px;">Location Types:</div>
                <div class="legend-item">
                    <span class="legend-color" style="background: #3a1a1a; border-color: #ff6b6b;"></span>
                    <span>Hub/Critical</span>
                </div>
                <div class="legend-item">
                    <span class="legend-color" style="background: #2a1a2a; border-color: #9c27b0;"></span>
                    <span>Transitional</span>
                </div>
                <div class="legend-item">
                    <span class="legend-color" style="background: #2a2210; border-color: #ffa500;"></span>
                    <span>High Priority</span>
                </div>
                <div class="legend-item">
                    <span class="legend-color" style="background: #1a1a2a; border-color: #4a9eff;"></span>
                    <span>Medium Priority</span>
                </div>
            </div>
            
            <div style="margin-top: 10px; padding-top: 8px; border-top: 1px solid #444;">
                <div style="font-size: 0.75em; color: #aaa;">Click locations for details</div>
            </div>
        </div>
        
        <!-- COMPASS -->
        <div class="compass">
            <div class="compass-inner">
                <div class="compass-label n">N</div>
                <div class="compass-label e">E</div>
                <div class="compass-label s">S</div>
                <div class="compass-label w">W</div>
            </div>
        </div>
    </div>

    <script>
        const connections = [
            // Walking west from Ray's
            { from: 'rays', to: 'main1', type: 'walk', color: '#4caf50' },
            { from: 'main1', to: 'main2', type: 'walk', color: '#4caf50' },
            { from: 'main2', to: 'blockbuster', type: 'walk', color: '#4caf50' },
            
            // Walking north from Ray's
            { from: 'rays', to: 'sidestreet', type: 'walk', color: '#4caf50' },
            { from: 'sidestreet', to: 'tonys', type: 'walk', color: '#4caf50' },
            
            // Door east from Ray's
            { from: 'rays', to: 'office', type: 'door', color: '#ff9800' },
            
            // Driving to downtown
            { from: 'rays', to: 'library', type: 'drive', color: '#e91e63' },
            { from: 'rays', to: 'police', type: 'drive', color: '#e91e63' },
            { from: 'rays', to: 'morrison', type: 'drive', color: '#e91e63' },
            { from: 'rays', to: 'bar', type: 'drive', color: '#e91e63' },
            
            // Driving to residential
            { from: 'rays', to: 'pinewood', type: 'drive', color: '#e91e63' },
            { from: 'rays', to: 'childhood', type: 'drive', color: '#e91e63' },
            { from: 'rays', to: 'lindas', type: 'drive', color: '#e91e63' },
            
            // Driving to cemetery
            { from: 'rays', to: 'cemetery', type: 'drive', color: '#e91e63' },
            
            // Fast travel from any location back (dashed blue - representing town map)
            { from: 'library', to: 'rays', type: 'fasttravel', color: '#2196f3' },
            { from: 'police', to: 'rays', type: 'fasttravel', color: '#2196f3' },
            { from: 'pinewood', to: 'rays', type: 'fasttravel', color: '#2196f3' },
        ];

        const locations = {
            'rays': { x: 780, y: 445 },
            'main1': { x: 600, y: 445 },
            'main2': { x: 440, y: 445 },
            'blockbuster': { x: 280, y: 445 },
            'sidestreet': { x: 780, y: 325 },
            'tonys': { x: 780, y: 205 },
            'office': { x: 960, y: 445 },
            'library': { x: 1175, y: 195 },
            'police': { x: 1175, y: 295 },
            'morrison': { x: 1175, y: 395 },
            'bar': { x: 1175, y: 495 },
            'pinewood': { x: 1375, y: 695 },
            'childhood': { x: 1375, y: 795 },
            'lindas': { x: 1175, y: 745 },
            'cemetery': { x: 1375, y: 195 },
        };

        const svg = document.getElementById('connections');
        
        connections.forEach(conn => {
            const from = locations[conn.from];
            const to = locations[conn.to];
            
            const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
            line.setAttribute('x1', from.x);
            line.setAttribute('y1', from.y);
            line.setAttribute('x2', to.x);
            line.setAttribute('y2', to.y);
            line.setAttribute('stroke', conn.color);
            line.setAttribute('stroke-width', conn.type === 'walk' ? '4' : '3');
            
            if (conn.type === 'fasttravel') {
                line.setAttribute('stroke-dasharray', '8,8');
                line.setAttribute('opacity', '0.4');
            } else if (conn.type === 'drive') {
                line.setAttribute('opacity', '0.7');
            } else {
                line.setAttribute('opacity', '0.9');
            }
            
            svg.appendChild(line);
            
            // Add directional marker
            if (conn.type !== 'fasttravel') {
                const angle = Math.atan2(to.y - from.y, to.x - from.x);
                const arrowLength = 12;
                const arrowWidth = 6;
                
                const arrow = document.createElementNS('http://www.w3.org/2000/svg', 'polygon');
                const tipX = to.x;
                const tipY = to.y;
                const baseX = tipX - arrowLength * Math.cos(angle);
                const baseY = tipY - arrowLength * Math.sin(angle);
                const leftX = baseX - arrowWidth * Math.cos(angle + Math.PI / 2);
                const leftY = baseY - arrowWidth * Math.sin(angle + Math.PI / 2);
                const rightX = baseX + arrowWidth * Math.cos(angle + Math.PI / 2);
                const rightY = baseY + arrowWidth * Math.sin(angle + Math.PI / 2);
                
                arrow.setAttribute('points', `${tipX},${tipY} ${leftX},${leftY} ${rightX},${rightY}`);
                arrow.setAttribute('fill', conn.color);
                arrow.setAttribute('opacity', conn.type === 'drive' ? '0.7' : '0.9');
                
                svg.appendChild(arrow);
            }
        });

        // Location details
        const details = {
            'rays': 'RAY\'S REWIND - Main hub. Front counter, video shelves, new releases. 60% of gameplay.',
            'main1': 'MAIN STREET 1 - Record store, clothing boutique. Walk west from Ray\'s. Pop culture opportunities.',
            'main2': 'MAIN STREET 2 - Arcade, pizza place, movie theater visible. Continue west to Blockbuster.',
            'blockbuster': 'BLOCKBUSTER VIDEO - Corporate rival. Comic relief location. End of walking route west.',
            'sidestreet': 'SIDE STREET - Alley with laundromat entrance. Walk north from Ray\'s toward apartment.',
            'tonys': 'TONY\'S APARTMENT - Personal hub. Evidence board, Unsolved Mysteries tapes. Above laundromat.',
            'office': 'BACK OFFICE - Through door from main store. VCR analysis station. Critical clues.',
            'library': 'PUBLIC LIBRARY - 5 min drive downtown. Microfiche research, newspaper archives.',
            'police': 'POLICE STATION - 5 min drive downtown. File tips, records access.',
            'morrison': 'MORRISON DEVELOPMENT - 5 min drive downtown. James Morrison office. Investigation.',
            'bar': 'THE BAR - 5 min drive downtown. Gossip source, David Kowalski location.',
            'pinewood': '247 PINEWOOD DRIVE - 10 min drive residential. Crime scene. View from street.',
            'childhood': 'CHILDHOOD NEIGHBORHOOD - 10 min drive residential. Tony & Alex\'s old homes. Memories.',
            'lindas': 'LINDA CHEN\'S HOUSE - 10 min drive residential. Optional suspect investigation.',
            'cemetery': 'CEMETERY/FUNERAL HOME - 15 min drive, edge of town. Funeral scene, red herrings.'
        };

        document.querySelectorAll('.location').forEach(loc => {
            loc.addEventListener('click', function() {
                const pos = this.style.left + ',' + this.style.top;
                for (const [key, detail] of Object.entries(details)) {
                    const keyPos = locations[key];
                    const locPos = (keyPos.x - 80) + 'px,' + (keyPos.y - 45) + 'px';
                    if (pos === locPos || pos === (keyPos.x - 80) + 'px,' + (keyPos.y - 44) + 'px') {
                        alert(detail);
                        return;
                    }
                }
            });
        });
    </script>
</body>
</html>