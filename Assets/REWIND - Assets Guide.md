# REWIND - Assets Guide

## Asset Organization Overview

This document tracks all visual, audio, and technical assets needed for game development. Use this as a checklist and reference for creating/commissioning assets.

---

## VISUAL ASSETS

### Character Sprites

#### Tony (Protagonist)
**Walking Animations (8 directions or 4 directions):**
- Walk North (back view)
- Walk South (front view)
- Walk East (right side)
- Walk West (left side)
- Walk NE, NW, SE, SW (if using 8-direction)

**Standing/Idle Animations:**
- Idle North (back view, subtle breathing/shifting)
- Idle South (front view, subtle animation)
- Idle East/West (side views)

**Action Animations:**
- Pick up item (bend down)
- Use item (reach forward)
- Examine (lean in, hand to chin)
- Talk (mouth movement, gestures)
- Open door
- Sit down
- Use phone
- Type on computer
- Use VCR

**Emotional States (for close-ups/cutscenes):**
- Neutral
- Surprised/shocked
- Sad/concerned
- Determined/angry
- Thoughtful

**Specifications:**
- Resolution: [320x200 or 640x400 - TBD]
- Color palette: [Define palette]
- Frame count per animation: [typically 4-8 frames for walk cycle]
- File format: PNG with transparency

---

#### Ray (Mentor/Antagonist)
**Walking Animations:**
- Walk North, South, East, West
- (Less movement than Tony, mostly stationary)

**Standing/Idle:**
- Idle behind counter (main position)
- Idle in back office
- Idle facing Tony (conversation)

**Action Animations:**
- Organizing tapes
- Using cash register
- Talking (animated)
- Looking concerned/worried
- Sitting (broken, confession scene)

**Emotional States:**
- Friendly/warm (Act 1-2)
- Concerned/worried (Act 2)
- Guilty/haunted (Act 2)
- Resigned/broken (Act 3)
- Teenage Ray (flashback) - optional

**Specifications:**
- Same resolution as Tony
- Distinct clothing/silhouette
- 30s male, casual but neat

---

#### Supporting Characters (NPCs)

**Mrs. Chen/Linda Chen:**
- Walk animations (simpler than main characters)
- Standing idle
- Talking animation
- Emotional: concerned, guilty, sad

**James Morrison:**
- Standing (main office)
- Sitting at desk
- Talking (formal, guarded)
- Emotional: cold, defensive, hostile

**David Kowalski:**
- Bar sitting position
- Standing
- Drinking animation
- Talking
- Emotional: distant, guilty, drunk

**Generic NPCs (reusable):**
- Businessman (suit)
- Teenager #1, #2 (casual, 80s fashion)
- Elderly person (shopping)
- Pizza delivery person
- Various funeral attendees

**Specifications:**
- Simpler animation (2-4 frames walk cycle)
- Can reuse/recolor for variety
- Lower priority than main characters

---

#### Young Tony & Alex (Flashbacks/Photos)
- Static images or simple animations
- Childhood/teenage versions
- For photos and memory sequences
- Age 15 appearance (1974)

---

### Background Art (Rooms/Locations)

#### Priority 1 - Critical Locations

**Ray's Rewind - Main Floor:**
- Full room view
- Shelves with video tapes (multiple sections)
- Front counter with computer, register, rewinder
- Door to back office (right side)
- Window to street (left/background)
- Exit door
- Section 8 curtain
- Cardboard standees
- Movie posters on walls
- Geometric carpet pattern
- Fluorescent lighting

**Ray's Rewind - Back Office:**
- Smaller, cluttered room
- Ray's desk with filing cabinet
- Storage shelves with boxes
- VCR/TV analysis station (prominent)
- Cork board with notes
- Coffee maker
- Time clock
- Safe
- No windows, artificial light

**Tony's Apartment:**
- Studio/one-bedroom layout
- Living area with couch, TV/VCR
- Evidence board (wall or cork board)
- Desk/workspace
- Kitchenette (partial view)
- Window showing outside
- Bookshelves
- Cluttered but organized
- Warm/dim lighting

---

#### Priority 2 - Transitional/Medium Use

**Main Street 1:**
- Street view with storefronts
- Record store window (left)
- Clothing boutique window (right)
- Payphone booth
- Newspaper box
- Bench
- Parked cars (wood-panel wagon, sedan)
- Sidewalk, street, streetlights
- Day/evening/night variants

**Main Street 2:**
- Continuation of street
- Arcade (Pixel Palace)
- Pizza place (Tony's Pizza)
- Electronics store (Circuit Circus)
- Movie theater marquee (background)
- More parked cars (DeLorean, compact)
- Bike rack
- Bus stop
- Different lighting variants

**Side Street/Alley:**
- Narrower street view
- Laundromat entrance (bottom)
- Metal stairs up to apartment (right)
- Dumpster (left)
- Brick walls
- Chain-link fence
- Dim streetlight
- Grittier feel

**Public Library:**
- Interior view
- Reference desk (foreground)
- Card catalog drawers
- Microfiche section (machines, filing cabinets)
- Book stacks (background)
- Reading tables
- Quiet, scholarly atmosphere
- "QUIET PLEASE" signs

---

#### Priority 3 - Lower Use Locations

**Back Office VCR Station (Close-up):**
- Detailed view for mini-games
- VCR controls visible
- TV screen showing footage
- Pause/play/rewind buttons
- Tracking adjustment

**Microfiche Reader (Close-up):**
- Detailed view for mini-game
- Screen showing newspaper
- Control dials
- Film threading mechanism
- Focus wheel

**Police Station:**
- Front desk area
- Waiting chairs
- Bulletin board
- Institutional/bland design

**Morrison Development Office:**
- Reception area with secretary desk
- James's office (executive, cold)
- Company photos on walls
- Professional but corporate

**247 Pinewood Drive:**
- Suburban street exterior
- Ranch house (ordinary)
- Driveway, lawn, mailbox
- Neighboring houses
- Safe, normal appearance

**Cemetery:**
- Outdoor cemetery view
- Gravestones (Alex's prominent)
- Trees, grass
- Somber atmosphere
- Funeral home interior (optional separate screen)

**The Bar:**
- Interior with bar counter
- Bar stools
- Booths
- Pool table (background)
- TV showing sports
- Dim lighting, dive bar feel

**Blockbuster Video:**
- Bright, corporate interior
- Organized shelves
- Clean, sterile
- Contrast to Ray's

**Childhood Neighborhood:**
- Residential street
- Older, working-class homes
- Tony's old house
- Alex's old house
- Slightly run-down

**Linda's House:**
- Small, neat home interior
- Books everywhere
- Teacher's modest comfort

---

#### Time/Weather Variants
For exterior locations, consider creating variants:
- **Time of Day:**
  - Morning (bright, sunrise colors)
  - Afternoon (full daylight)
  - Evening (sunset, long shadows)
  - Night (streetlights, darker)
  
- **Weather:**
  - Clear/normal
  - Rainy (puddles, darker sky)
  - Optional: overcast

**Implementation:**
- Can use color filters/overlays in AGS
- Only key locations need full variants
- Transitional screens benefit most

---

### Interactive Objects/Hotspots

#### Inventory Items (Player can pick up/carry)
- VHS tapes (multiple, generic tape sprite)
- Marked/special tapes (evidence tapes - different color?)
- Polaroid photos (of evidence)
- Newspaper clippings
- Quarters (for payphone, copying)
- Keys (back office key, etc.)
- Notebook (Tony's investigation notes)
- Splicing tape (for repair puzzle)
- Screwdriver (for opening cassettes)
- Coffee (consumable, flavor)
- Polaroid camera
- Handkerchief (disguise voice)
- Evidence folder/envelope

**Specifications:**
- Inventory item size: consistent (e.g., 32x32 or 64x64 pixels)
- Clear, recognizable icons
- Can show larger view when examined

---

#### Static Objects (In rooms, non-movable)
- Video shelves (with tape spines visible)
- Computer terminal (DOS screen)
- Cash register
- VCR machines (multiple)
- TVs (various sizes)
- Filing cabinets
- Desks, chairs
- Phones (rotary, push-button)
- Payphones
- Newspaper boxes
- Doors (closed, open states)
- Windows
- Posters, standees
- Evidence board (with pins, string)
- Microfiche reader
- Cars (parked)
- Gravestones

**Specifications:**
- Integrated into background or separate layers
- Some need multiple states (open/closed, on/off)

---

### User Interface (UI) Elements

#### Main Game UI
**Inventory Bar:**
- Background design (bottom of screen?)
- Slots for items
- Scroll arrows if needed
- Selected item highlight

**Cursor/Mouse Pointer:**
- Default cursor
- Walk cursor (feet)
- Examine cursor (magnifying glass)
- Use/interact cursor (hand)
- Talk cursor (speech bubble)
- Hotspot highlight cursor
- Loading/thinking cursor

**Dialogue Box:**
- Background panel
- Text area
- Character portrait area (optional)
- Choice buttons/options
- Next/continue indicator

**Action Verbs (if using verb coin/interface):**
- Look
- Use
- Pick Up
- Talk
- Walk To

**Menus:**
- Main menu background
- Options menu
- Save/Load menu
- Inventory screen (if full-screen)

---

#### Title Screen & Menus
**Title Screen:**
- Game logo: "REWIND"
- Background art (Ray's Rewind storefront? VCR? 80s aesthetic)
- Menu options: New Game, Continue, Load, Options, Credits, Quit
- 80s/VHS aesthetic

**Loading Screens:**
- Optional between major locations
- "Please Stand By" TV static effect?
- VHS tracking effect

**Pause Menu:**
- Background overlay
- Options: Resume, Save, Load, Options, Main Menu

---

#### In-Game UI Elements
**Evidence Board (Tony's Apartment):**
- Cork board texture
- Pinned photos
- String connecting clues
- Notes/newspaper clippings
- Can add items during game

**Computer Terminal (DOS Interface):**
- Green screen CRT look
- Blinking cursor
- Text interface
- Command prompt
- Rental database screens

**VCR Controls (Mini-game):**
- Play, Pause, Stop, Rewind, Fast-forward buttons
- Frame advance buttons
- Tracking adjustment
- On-screen display

**Microfiche Reader (Mini-game):**
- Viewing screen showing newspaper
- Navigation controls
- Focus adjustment wheel
- Date selector

---

#### HUD Elements
**Optional Always-Visible:**
- Current location name
- Time of day indicator
- Objective tracker (optional)
- Hint button (optional)

---

### Cutscene Art

#### Act 1 Climax - Finding Alex's Photo
- Close-up of photo (Tony and Alex as kids)
- Close-up of Tony's shocked face
- Split-screen comparison (photo vs. footage)

#### Act 2 - Funeral Scene
- Wide shot of funeral home
- Cemetery establishing shot
- Close-up of Alex's headstone
- Mourners gathered

#### Act 3 - Confrontation
- Tony and Ray facing each other
- TV showing compiled evidence
- Close-up of Ray's broken expression
- The phone (symbolic)

#### Endings
**Justice Ending:**
- Ray in handcuffs
- Empty video store
- Tony packing boxes
- Final shot (varies)

**Mercy Ending:**
- Ray walking away
- Tony watching
- Package arriving
- Store "OPEN" sign flip

#### Driving Cutscenes
- Tony's car (exterior view)
- Dashboard view (optional)
- Passing scenery (can be simple/abstract)
- Arrival at destinations

**Specifications:**
- Can be higher detail than game sprites
- Static images with transitions
- Or simple animations (2-3 frames)

---

#### Flashback/Memory Sequences
- 1974 construction site (Pinewood Heights)
- Young Tony and Alex playing
- The incident (keep tasteful, not graphic)
- Can be illustrated stills vs. animated

---

### Animated Elements

#### Environmental Animations
- Rain effects (overlay)
- TV static
- Computer screen flicker
- VCR tape spinning
- Clock ticking
- Neon signs blinking
- Traffic lights changing
- Steam from laundromat
- Arcade game lights

#### UI Animations
- Cursor animations
- Menu transitions
- Text scroll effects
- Dialogue box appear/disappear
- Item pickup animation
- Page turn (notebook)

---

### Fake Movie Titles & Posters

**Video Store Shelf Labels:**
See "Fake Movie Titles" document for complete list

**Posters/Standees (Visible in Store):**
- 5-10 prominent fake movie posters
- Character standees (parody versions)
- VHS cover art visible on shelves
- "New Release" stickers

**Design Specifications:**
- Must be clearly parody/transformative
- 80s movie poster aesthetic
- Can be low detail (background elements)
- Higher detail for interactive/story-relevant ones

---

### Photo/Polaroid Assets

**Evidence Photos Tony Takes:**
- Freeze frames from VHS footage
- Suspicious details
- License plates
- Background elements
- Ray at location (confession tape frame)

**Childhood Photos:**
- Tony and Alex as kids
- Various memories
- Old yearbook photos

**Morrison Family Photos:**
- Young Alex with family
- Company events
- In frames on desks/walls

**Specifications:**
- Polaroid frame border
- Slightly aged/faded look for old photos
- Clear for evidence photos

---

## AUDIO ASSETS

### Music Tracks

#### Main Theme
- Title screen music
- Credits music
- 80s synth aesthetic
- Mysterious but nostalgic tone

#### Location Themes

**Ray's Rewind:**
- Upbeat, friendly (Act 1)
- Slightly tense (Act 2)
- Somber (Act 3)
- 80s pop influence

**Tony's Apartment:**
- Quiet, contemplative
- Investigation mood
- Slight tension

**Main Street (Transitional):**
- Light, busy
- 80s street ambience
- Record store music bleeding through

**Library:**
- Quiet, studious
- Minimal music
- Ambient whisper sounds

**Bar:**
- Jukebox 80s rock
- Dive bar atmosphere
- Melancholy undertones

**Cemetery:**
- Somber, respectful
- Emotional weight
- Piano or strings

**Driving:**
- Car radio music (80s hits)
- Can change stations
- Short loops

**Confrontation (Act 3):**
- Tense, emotional
- Building to crescendo
- Strings, minor key

#### Emotional Cues
- Mystery/Investigation
- Tension/Suspense
- Sadness/Loss
- Revelation/Discovery
- Resolution (both endings)

**Specifications:**
- Format: OGG or MP3
- Loopable where appropriate
- Consistent volume levels
- 80s aesthetic throughout

---

### Sound Effects (SFX)

#### Interface Sounds
- Menu select
- Menu back/cancel
- Item pickup
- Item use
- Dialogue advance
- Save/load confirmation
- Error sound

#### Environmental Ambient
**Ray's Rewind:**
- Store ambience (quiet hum)
- Door chime (customers entering)
- Distant traffic
- Fluorescent light buzz

**Tony's Apartment:**
- Clock ticking
- Refrigerator hum
- Street sounds from window
- Laundromat machines below

**Main Street:**
- Traffic passing
- People talking (murmur)
- Arcade sounds (distant)
- Record store music
- Footsteps on sidewalk

**Library:**
- Pages turning
- Whispers
- Footsteps (echoing)
- Chair scraping
- Very quiet ambience

**Bar:**
- Jukebox music
- Glasses clinking
- Pool balls
- Murmured conversations
- Door opening

**Cemetery:**
- Wind in trees
- Birds (occasional)
- Quiet, minimal

---

#### Action Sounds

**VCR/Tape Related:**
- VCR insert tape
- VCR eject tape
- Play button press
- Stop button press
- Rewind sound
- Fast-forward sound
- Tape tracking adjustment
- Static/snow
- Tape damage sounds

**Technology:**
- Computer keyboard typing
- Computer beep/boop (DOS)
- Printer (dot matrix)
- Phone dial (rotary)
- Phone dial (touch-tone)
- Phone ringing
- Phone pickup/hangup
- Payphone coin insert
- Camera shutter (Polaroid)
- Polaroid photo developing sound

**Doors/Movement:**
- Door open (various types)
- Door close
- Door creak
- Keys jingling
- Lock turning
- Footsteps (carpet)
- Footsteps (tile)
- Footsteps (pavement)
- Stairs (metal)
- Car door open/close
- Car engine start
- Car driving

**Office/Objects:**
- Filing cabinet open/close
- Drawer open/close
- Paper rustling
- Pen writing
- Stapler
- Coffee pouring
- Drinking
- Chair sitting/standing

**Weather:**
- Rain (light)
- Rain (heavy)
- Thunder (distant)
- Wind

**Emotional/Cutscene:**
- Gasp
- Sigh
- Breathing (heavy, nervous)
- Crying (subtle)

**Specifications:**
- Format: OGG or WAV
- Consistent volume
- Short duration (< 5 seconds mostly)
- Clear, not muddy

---

### Voice Acting (Optional)

If including voice acting:

#### Main Characters
**Tony (Protagonist):**
- Male, ~30 years old
- Neutral American accent
- Dry, thoughtful delivery
- Observant, intelligent
- Range: casual to intense
- Estimated lines: 500-800

**Ray (Mentor/Antagonist):**
- Male, ~32 years old
- Warm, friendly (mostly)
- Guilt underneath
- Range: jovial to broken
- Estimated lines: 300-500

**Alex (Victim - flashbacks/memories only):**
- Gender neutral voice
- Teenager (15)
- Brief lines only
- Estimated lines: 10-20

#### Supporting Characters
**Linda Chen:**
- Female, late 30s
- Caring but guilt-ridden
- Emotional range
- Estimated lines: 50-100

**James Morrison:**
- Male, 45-50
- Cold, professional
- Defensive
- Estimated lines: 40-80

**David Kowalski:**
- Male, ~32
- Rough, blue-collar
- Drunk, guilty
- Estimated lines: 40-80

**Generic NPCs:**
- Various customers
- Police officer
- Bartender
- Librarian
- 5-10 lines each

**Narrator (Optional):**
- For Tony's internal thoughts
- Could be Tony's voice but different processing
- Or just text

**Specifications:**
- Format: OGG
- Consistent quality/levels
- Room tone for editing
- Multiple takes
- Character voice reference recordings

---

## WRITING ASSETS

### Dialogue Scripts

**Format for Each Scene:**
```
[Location Name]
[Character Names Present]

[Scene description]

CHARACTER NAME
Dialogue line here.

TONY
Response here.

[Action description]

CHARACTER NAME
More dialogue.
```

#### Required Dialogue Scenes
- All NPC conversations
- Tony's internal monologue
- Cutscene narration
- Tutorial instructions
- Item examination text
- Location descriptions

**Specifications:**
- Keep conversational and period-appropriate
- Tony's voice: dry, observant, empathetic
- Avoid anachronisms (no modern slang)
- Natural 1989 speech patterns

---

### Item Descriptions

**For Every Inventory Item:**
- Short name (displayed)
- Examination text (when clicked)
- Usage hints (if applicable)

**Example:**
```
Item: VHS Tape (Strange Footage)
Examination: "This comedy tape has something spliced into the middle. 
About 30 seconds of grainy footage from what looks like the 1970s."
```

**For Every Hotspot:**
- Object name
- Examination text
- Can interact? What happens?

---

### Location Descriptions

**For Each Room:**
- Arrival text (first time)
- General description
- Time-specific variations

**Example:**
```
Location: Ray's Rewind - Main Floor
First Visit: "Ray's Rewind Video - your home away from home for the 
past few years. The smell of popcorn and plastic cases, the hum of 
rewinding machines, and Ray's friendly face behind the counter. 
It's comforting in its familiarity."

General: "The main floor of Ray's video store. Shelves of tapes 
organized by genre, the counter with its ancient computer, and 
Ray usually somewhere nearby."
```

---

### Fake Movie Titles & Descriptions

**For Video Store Shelves:**
See separate "Fake Movie Titles" document

**For Each Fake Movie:**
- Parody title
- Genre
- Year
- Brief plot description (for flavor)
- Cover art description

---

### Character Bios (For Voice Actors/Reference)

**For Each Character:**
- Full name
- Age
- Physical description
- Personality traits
- Background summary
- Voice direction notes
- Key scenes they appear in

**Example:**
```
Character: Tony
Age: ~30
Physical: Brown hair, casual dresser (jeans, t-shirt, sometimes flannel), 
average build
Personality: Observant, empathetic, dry humor, loyal, true crime obsessed, 
struggles with confrontation
Background: Video store clerk, childhood friend of Alex, stuck in hometown
Voice: Neutral American accent, thoughtful delivery, not overly emotional 
but depth underneath
Key Scenes: Throughout (protagonist)
```

---

## TECHNICAL ASSETS

### Fonts

#### Main Game Font
- Pixel font or period-appropriate font
- Readable at chosen resolution
- For dialogue, descriptions, UI

**Considerations:**
- 80s aesthetic but readable
- Anti-aliased or pixel-perfect?
- Multiple sizes needed

#### Special Fonts
- Computer terminal (monospace, green)
- Newspaper (serif, typewriter-esque)
- Credits font
- Title/logo font

**Specifications:**
- Format: TTF or OTF
- License: Free for commercial use
- Multiple weights if needed

---

### Color Palettes

#### Overall Game Palette
- 80s aesthetic: warm, slightly faded
- Not too saturated
- Nostalgic feel

**Suggested Palette:**
- Warm neutrals (browns, tans, beiges)
- Faded reds, blues
- Neon accents (sparingly)
- VHS tape blacks (not pure black)

#### Location-Specific Palettes
- **Ray's Store:** Warm, inviting (oranges, browns)
- **Tony's Apartment:** Cooler, blue-tinted
- **Cemetery:** Desaturated, grays
- **Bar:** Dark, amber lighting
- **Main Street:** Bright, varied

**Specifications:**
- Define hex codes for consistency
- Create palette swatches
- Share with all artists

---

### Animation Specifications

#### Walk Cycles
- Frames per cycle: 4-8 frames
- Speed: [X frames per second]
- Directions: 4 or 8

#### Idle Animations
- Subtle movement
- Loop length: 2-4 seconds
- Breathing, weight shifting

#### Action Animations
- Clear, readable
- Consistent timing
- 3-6 frames typically

**Specifications:**
- Frame rate: 10-15 FPS (common for point-and-click)
- Consistent across all characters
- Smooth loops

---

### Resolution & Technical Specs

**Game Resolution:**
- [ ] 320x200 (authentic 90s, easier to create)
- [ ] 640x400 (more detail, still retro)
- [ ] 640x480 (common retro resolution)
- [ ] 1920x1080 (modern, more work)
- [ ] Other: _______

**Sprite Sizes:**
- Character height: [X pixels]
- Inventory items: [consistent size]
- Hotspot objects: [as needed]

**File Formats:**
- Sprites: PNG with transparency
- Backgrounds: PNG or BMP
- Music: OGG
- SFX: OGG or WAV
- Fonts: TTF/OTF

---

## ASSET CREATION PRIORITY

### Phase 1 - Prototype/Demo (Critical Path)
1. Tony sprite (basic walk + idle)
2. Ray sprite (basic idle + talk)
3. Ray's Rewind main floor background
4. Tony's apartment background
5. Basic UI elements (cursor, inventory bar)
6. Essential inventory items (tape, notebook)
7. Basic SFX (footsteps, door, VCR)
8. Test dialogue portraits (optional)

### Phase 2 - Act 1 Complete
1. Main Street transitional screens
2. Side Street screen
3. More Tony animations (examine, use)
4. Mrs. Chen sprite
5. More inventory items
6. Computer interface graphics
7. Evidence board graphics
8. Music: Main theme, Ray's store theme
9. More SFX

### Phase 3 - Act 2 Complete
1. All investigation location backgrounds
2. All NPC sprites (James, Linda, David)
3. All location music
4. VCR mini-game graphics
5. Microfiche mini-game graphics
6. Funeral/cemetery assets
7. Driving cutscene art
8. Complete SFX library

### Phase 4 - Act 3 & Polish
1. Confrontation scene assets
2. Both ending cutscene art
3. Title screen
4. Credits screen
5. Polish animations
6. Voice acting (if included)
7. Final SFX
8. Menu music

---

## ASSET TRACKING

### Spreadsheet/Checklist Suggested Columns:
- Asset Name
- Type (sprite, background, SFX, music, etc.)
- Priority (1-4)
- Status (Not Started, In Progress, Complete, Approved)
- Assigned To (if team)
- Notes
- File Location
- Date Completed

### File Organization Structure:
```
/Assets
  /Graphics
    /Characters
      /Tony
      /Ray
      /NPCs
    /Backgrounds
      /Interior
      /Exterior
    /UI
    /Objects
    /Cutscenes
  /Audio
    /Music
    /SFX
    /Voice (if applicable)
  /Fonts
  /Documents
    dialogue_scripts.txt
    item_descriptions.txt
    character_bios.txt
```

---

## COMMISSIONING ASSETS

### If Hiring Artists

**What to Provide:**
- This asset guide
- Reference images/mood boards
- Style guide (color palette, resolution, aesthetic)
- Character descriptions with reference images
- Location descriptions with reference images
- Technical specifications

**What to Request:**
- Source files (PSD, etc.)
- Multiple export sizes if needed
- Naming conventions followed
- Organized layers
- Revision rounds included

### If Creating Yourself

**Tools Commonly Used:**
- **Pixel Art:** Aseprite, Pyxel Edit, Photoshop
- **Vector Art:** Inkscape (free), Adobe Illustrator
- **Backgrounds:** Photoshop, GIMP (free), Krita (free)
- **Animation:** Aseprite, DragonBones, Spine
- **Audio Editing:** Audacity (free), Reaper
- **Music:** FL Studio, Ableton, LMMS (free)

---

## PLACEHOLDER ASSETS

During development, use placeholders:
- Colored rectangles for characters
- Solid color backgrounds
- Text labels for hotspots
- Royalty-free temp music
- Simple beep SFX

Replace systematically as real assets complete.

---

## LICENSING & LEGAL

### Ensure All Assets Are:
- Original creations
- Licensed for commercial use (if sourced)
- Properly credited (if required)
- Documented (keep licenses/receipts)

### Fake Movie Titles/Posters:
- Must be transformative parody
- Don't use actual copyrighted titles
- Don't reproduce copyrighted art
- Make clear they're fictional

### Music:
- Original composition, OR
- Licensed appropriately, OR
- Royalty-free with commercial license

---

*Document Version: 1.0*  
*Last Updated: [Current Date]*