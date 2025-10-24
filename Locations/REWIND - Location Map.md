<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Rewind - Location Map</title>
    <style>
        body {
            margin: 0;
            padding: 20px;
            font-family: 'Courier New', monospace;
            background: #2a2a2a;
            color: #e0e0e0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .container {
            max-width: 1200px;
            width: 100%;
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
            background: #1a1a1a;
            border: 3px solid #444;
            border-radius: 8px;
            padding: 30px;
            position: relative;
        }
        .location {
            background: #333;
            border: 2px solid #555;
            border-radius: 6px;
            padding: 12px 16px;
            margin: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
        }
        .location:hover {
            background: #404040;
            border-color: #ff6b6b;
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(255, 107, 107, 0.3);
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
            font-size: 1.1em;
            margin-bottom: 4px;
            color: #fff;
        }
        .location-type {
            font-size: 0.8em;
            color: #888;
            font-style: italic;
        }
        .location-importance {
            font-size: 0.75em;
            color: #aaa;
            margin-top: 4px;
        }
        .area {
            margin-bottom: 30px;
        }
        .area-title {
            font-size: 1.3em;
            color: #ff6b6b;
            margin-bottom: 15px;
            padding-bottom: 8px;
            border-bottom: 2px solid #444;
        }
        .hub {
            text-align: center;
            margin-bottom: 40px;
        }
        .hub .location {
            display: inline-block;
            font-size: 1.2em;
            padding: 20px 30px;
            background: #3a1a1a;
            border: 3px solid #ff6b6b;
            box-shadow: 0 0 20px rgba(255, 107, 107, 0.3);
        }
        .legend {
            margin-top: 30px;
            padding: 20px;
            background: #1a1a1a;
            border: 2px solid #444;
            border-radius: 6px;
        }
        .legend-title {
            font-weight: bold;
            margin-bottom: 10px;
            color: #ff6b6b;
        }
        .legend-item {
            display: inline-block;
            margin-right: 20px;
            margin-bottom: 8px;
            font-size: 0.9em;
        }
        .legend-color {
            display: inline-block;
            width: 20px;
            height: 20px;
            border-radius: 3px;
            margin-right: 6px;
            vertical-align: middle;
            border: 2px solid #555;
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 12px;
        }
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0,0,0,0.8);
            z-index: 1000;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .modal.active {
            display: flex;
        }
        .modal-content {
            background: #2a2a2a;
            border: 3px solid #ff6b6b;
            border-radius: 8px;
            padding: 30px;
            max-width: 600px;
            max-height: 80vh;
            overflow-y: auto;
        }
        .modal-title {
            font-size: 1.5em;
            color: #ff6b6b;
            margin-bottom: 15px;
        }
        .modal-close {
            float: right;
            font-size: 1.5em;
            cursor: pointer;
            color: #888;
        }
        .modal-close:hover {
            color: #ff6b6b;
        }
        .modal-section {
            margin-bottom: 15px;
        }
        .modal-section strong {
            color: #ffa500;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎬 REWIND - Location Map 🎬</h1>
        <div class="subtitle">Point-and-Click Adventure Game - 1989 Setting</div>
        
        <div class="map-container">
            <!-- Main Hub -->
            <div class="hub">
                <div class="location critical" onclick="showDetails('rays-rewind')">
                    <div class="location-title">⭐ RAY'S REWIND VIDEO STORE ⭐</div>
                    <div class="location-type">Main Hub - Interior</div>
                    <div class="location-importance">Critical Location (60% of gameplay)</div>
                </div>
            </div>

            <!-- Primary Locations -->
            <div class="area">
                <div class="area-title">PRIMARY LOCATIONS</div>
                <div class="grid">
                    <div class="location critical" onclick="showDetails('back-office')">
                        <div class="location-title">Ray's Back Office</div>
                        <div class="location-type">Interior - Restricted</div>
                        <div class="location-importance">Critical - Major Clues</div>
                    </div>
                    <div class="location high" onclick="showDetails('tonys-apartment')">
                        <div class="location-title">Tony's Apartment</div>
                        <div class="location-type">Interior - Personal Hub</div>
                        <div class="location-importance">High - Evidence Board</div>
                    </div>
                    <div class="location high" onclick="showDetails('library')">
                        <div class="location-title">Public Library</div>
                        <div class="location-type">Interior - Research</div>
                        <div class="location-importance">High - Microfiche Puzzles</div>
                    </div>
                    <div class="location high" onclick="showDetails('pinewood')">
                        <div class="location-title">247 Pinewood Drive</div>
                        <div class="location-type">Exterior - Crime Scene</div>
                        <div class="location-importance">High - Dramatic Location</div>
                    </div>
                    <div class="location medium" onclick="showDetails('cemetery')">
                        <div class="location-title">Cemetery / Funeral Home</div>
                        <div class="location-type">Interior/Exterior</div>
                        <div class="location-importance">Medium-High - Red Herrings</div>
                    </div>
                    <div class="location medium" onclick="showDetails('police')">
                        <div class="location-title">Police Station</div>
                        <div class="location-type">Interior - Official</div>
                        <div class="location-importance">Medium - Information</div>
                    </div>
                </div>
            </div>

            <!-- Secondary Locations -->
            <div class="area">
                <div class="area-title">SECONDARY LOCATIONS</div>
                <div class="grid">
                    <div class="location medium" onclick="showDetails('morrison')">
                        <div class="location-title">Morrison Development</div>
                        <div class="location-type">Interior - Office</div>
                        <div class="location-importance">Medium - Investigation</div>
                    </div>
                    <div class="location low" onclick="showDetails('childhood')">
                        <div class="location-title">Childhood Neighborhood</div>
                        <div class="location-type">Exterior - Memory</div>
                        <div class="location-importance">Low-Medium - Context</div>
                    </div>
                    <div class="location low" onclick="showDetails('bar')">
                        <div class="location-title">The Bar</div>
                        <div class="location-type">Interior - Social</div>
                        <div class="location-importance">Low-Medium - Gossip</div>
                    </div>
                    <div class="location low" onclick="showDetails('lindas')">
                        <div class="location-title">Linda Chen's House</div>
                        <div class="location-type">Interior - Optional</div>
                        <div class="location-importance">Low - Suspect Investigation</div>
                    </div>
                    <div class="location low" onclick="showDetails('blockbuster')">
                        <div class="location-title">Blockbuster Video</div>
                        <div class="location-type">Interior - Optional</div>
                        <div class="location-importance">Very Low - Comic Relief</div>
                    </div>
                </div>
            </div>

            <!-- Legend -->
            <div class="legend">
                <div class="legend-title">IMPORTANCE LEGEND</div>
                <div class="legend-item">
                    <span class="legend-color" style="background: #2a1a1a; border-color: #ff6b6b;"></span>
                    Critical
                </div>
                <div class="legend-item">
                    <span class="legend-color" style="background: #2a2210; border-color: #ffa500;"></span>
                    High
                </div>
                <div class="legend-item">
                    <span class="legend-color" style="background: #1a1a2a; border-color: #4a9eff;"></span>
                    Medium
                </div>
                <div class="legend-item">
                    <span class="legend-color" style="background: #333; border-color: #888;"></span>
                    Low
                </div>
            </div>
        </div>
    </div>

    <!-- Modal -->
    <div class="modal" id="modal">
        <div class="modal-content">
            <span class="modal-close" onclick="closeModal()">&times;</span>
            <div class="modal-title" id="modalTitle"></div>
            <div id="modalBody"></div>
        </div>
    </div>

    <script>
        const locationDetails = {
            'rays-rewind': {
                title: "Ray's Rewind Video Store - Main Floor",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior - Main Hub</div>
                    <div class="modal-section"><strong>Importance:</strong> Critical (60% of gameplay)</div>
                    <div class="modal-section"><strong>Access:</strong> Day hours (10 AM - 10 PM)</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Classic 1980s video store with geometric carpet, movie posters, cardboard standees, and fluorescent lighting. Central hub for most gameplay activities.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Front counter with DOS computer system (major puzzle element)</li>
                            <li>Video shelves organized by genre (Action, Horror, Sci-Fi, Comedy, etc.)</li>
                            <li>New Releases wall behind counter</li>
                            <li>Section 8 adult area (curtained off)</li>
                            <li>Tape rewinding machine</li>
                            <li>Various NPCs including Ray and regular customers</li>
                        </ul>
                    </div>
                `
            },
            'back-office': {
                title: "Ray's Rewind - Back Office/Stockroom",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior - Restricted Area</div>
                    <div class="modal-section"><strong>Importance:</strong> Critical - Major clues</div>
                    <div class="modal-section"><strong>Access:</strong> Unlocked mid-game</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Small, cluttered office with no windows. Dusty boxes stacked everywhere. Ray's personal sanctuary.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>VCR/TV analysis station for examining footage (CRITICAL)</li>
                            <li>Ray's desk with filing cabinet</li>
                            <li>Storage shelves with tape repair equipment</li>
                            <li>Archive boxes labeled by year</li>
                            <li>Hidden elements connecting Ray to the case</li>
                        </ul>
                    </div>
                `
            },
            'tonys-apartment': {
                title: "Tony's Apartment",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior - Personal Hub</div>
                    <div class="modal-section"><strong>Importance:</strong> High - Character development</div>
                    <div class="modal-section"><strong>Access:</strong> Always accessible</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Small studio apartment above a laundromat. Bachelor pad with organized chaos and true crime obsession visible throughout.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Evidence Board (appears after Act 1) - visual progress tracker</li>
                            <li>VHS collection of Unsolved Mysteries episodes</li>
                            <li>Desk workspace for notes and analysis</li>
                            <li>Closet with childhood boxes (Alex photos location)</li>
                            <li>Answering machine for messages</li>
                        </ul>
                    </div>
                `
            },
            'library': {
                title: "Public Library",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior - Research Hub</div>
                    <div class="modal-section"><strong>Importance:</strong> High - Major research location</div>
                    <div class="modal-section"><strong>Access:</strong> Library hours (9 AM - 6 PM)</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Small town library with dated but well-maintained facilities. Quiet atmosphere enforced by strict librarian.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Microfiche section with newspaper archives 1970-1989 (CRITICAL)</li>
                            <li>Card catalog system (puzzle element)</li>
                            <li>Local history and true crime sections</li>
                            <li>Old phone books and city directories</li>
                            <li>Map/reference section with historical town maps</li>
                        </ul>
                    </div>
                `
            },
            'pinewood': {
                title: "247 Pinewood Drive - Pinewood Heights",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Exterior - Crime Scene</div>
                    <div class="modal-section"><strong>Importance:</strong> High - Dramatic location</div>
                    <div class="modal-section"><strong>Access:</strong> Any time (public street)</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Normal suburban street in fully developed neighborhood. Ordinary ranch-style home built over the crime scene. Dramatic irony: life built literally on tragedy.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>View from street only (cannot enter private property)</li>
                            <li>Flashback option to see 1974 construction site</li>
                            <li>Contrast between dangerous past and safe present</li>
                            <li>Possible neighbor interactions</li>
                        </ul>
                    </div>
                `
            },
            'cemetery': {
                title: "Cemetery / Funeral Home",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior/Exterior</div>
                    <div class="modal-section"><strong>Importance:</strong> Medium-High - Red herrings</div>
                    <div class="modal-section"><strong>Access:</strong> Specific story sequence</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Funeral home interior and outdoor cemetery. Somber setting for Alex's burial service 15 years after death.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Funeral service scene (abbreviated, emotional)</li>
                            <li>Guest book to examine</li>
                            <li>Interactions with suspects: James Morrison, Linda Chen, David Kowalski</li>
                            <li>Alex's grave with fresh headstone</li>
                            <li>Note who attends and who doesn't (Ray's absence/presence)</li>
                        </ul>
                    </div>
                `
            },
            'police': {
                title: "Police Station",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior - Official</div>
                    <div class="modal-section"><strong>Importance:</strong> Medium - Information source</div>
                    <div class="modal-section"><strong>Access:</strong> Day hours (8 AM - 5 PM for records)</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Small town police station. Dated but functional. Limited access to back areas. Skeptical of amateur investigators.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Front desk with duty officer</li>
                            <li>Anonymous tip filing (puzzle: how to file without ID)</li>
                            <li>Records room (if accessible) with Alex's cold case file</li>
                            <li>Must provide concrete evidence to be taken seriously</li>
                            <li>Check case status after body discovered</li>
                        </ul>
                    </div>
                `
            },
            'morrison': {
                title: "Morrison Development Corp Office",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior - Professional Office</div>
                    <div class="modal-section"><strong>Importance:</strong> Medium - Investigation</div>
                    <div class="modal-section"><strong>Access:</strong> Business hours (9 AM - 5 PM, weekdays)</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Professional office building, second floor suite. Corporate atmosphere. Access guarded by secretary.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Reception area with company history displays</li>
                            <li>James Morrison's office (if accessible) - cold, professional</li>
                            <li>Photos showing young Alex and family</li>
                            <li>Possible connection to Ray's family business destruction</li>
                            <li>Information about 1973-1974 projects</li>
                        </ul>
                    </div>
                `
            },
            'childhood': {
                title: "Tony's Childhood Neighborhood",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Exterior - Memory Location</div>
                    <div class="modal-section"><strong>Importance:</strong> Low-Medium - Context</div>
                    <div class="modal-section"><strong>Access:</strong> Any time</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Working-class area where Tony and Alex grew up. Older homes. Nostalgia mixed with decay.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Tony's childhood home (exterior, different family now)</li>
                            <li>Alex's old house (exterior)</li>
                            <li>Memory sequences possible</li>
                            <li>Park, corner store, school in distance</li>
                            <li>Triggers memories and provides emotional context</li>
                        </ul>
                    </div>
                `
            },
            'bar': {
                title: "The Bar / Local Hangout",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior - Social</div>
                    <div class="modal-section"><strong>Importance:</strong> Low-Medium - Gossip source</div>
                    <div class="modal-section"><strong>Access:</strong> Evening/night hours</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Dive bar, longtime establishment. Where locals gather and trade stories. Jukebox playing 80s rock.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Bar with stools, booths, pool table, dartboard</li>
                            <li>Bartender who knows everyone</li>
                            <li>Regular patrons as gossip sources</li>
                            <li>David Kowalski may be found here</li>
                            <li>Overhear conversations about past events</li>
                            <li>Red herring clues and town atmosphere</li>
                        </ul>
                    </div>
                `
            },
            'lindas': {
                title: "Linda Chen's House",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior - Optional</div>
                    <div class="modal-section"><strong>Importance:</strong> Low - Suspect investigation</div>
                    <div class="modal-section"><strong>Access:</strong> If story requires</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Small, neat home in quiet neighborhood. Teacher's modest comfort. Books everywhere.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Linda's personal space</li>
                            <li>Evidence of her Alex case obsession (innocent)</li>
                            <li>Newspaper clippings and notes</li>
                            <li>Shows her guilt about not preventing Alex's death</li>
                            <li>Dedication to helping troubled teens now</li>
                        </ul>
                    </div>
                `
            },
            'blockbuster': {
                title: "Blockbuster Video",
                content: `
                    <div class="modal-section"><strong>Type:</strong> Interior - Optional</div>
                    <div class="modal-section"><strong>Importance:</strong> Very Low - Comic relief</div>
                    <div class="modal-section"><strong>Access:</strong> Business hours</div>
                    <div class="modal-section">
                        <strong>Description:</strong> Corporate chain store. Bright, clean, organized. Soulless contrast to Ray's personal touch.
                    </div>
                    <div class="modal-section">
                        <strong>Key Features:</strong>
                        <ul>
                            <li>Comic relief location only</li>
                            <li>Corporate drone manager (contrast to Ray)</li>
                            <li>No story clues here</li>
                            <li>Reinforces why Ray's place is special</li>
                            <li>Optional Easter eggs for humor</li>
                        </ul>
                    </div>
                `
            }
        };

        function showDetails(locationId) {
            const details = locationDetails[locationId];
            if (details) {
                document.getElementById('modalTitle').textContent = details.title;
                document.getElementById('modalBody').innerHTML = details.content;
                document.getElementById('modal').classList.add('active');
            }
        }

        function closeModal() {
            document.getElementById('modal').classList.remove('active');
        }

        // Close modal when clicking outside
        document.getElementById('modal').addEventListener('click', function(e) {
            if (e.target === this) {
                closeModal();
            }
        });

        // Close modal with Escape key
        document.addEventListener('keydown', function(e) {
            if (e.key === 'Escape') {
                closeModal();
            }
        });
    </script>
</body>
</html>