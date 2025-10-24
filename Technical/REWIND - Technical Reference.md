# REWIND - Technical Reference

## AGS (Adventure Game Studio) Setup

### Software Requirements

**AGS Editor:**
- Version: 3.6.0 or later (recommended)
- Download: https://www.adventuregamestudio.co.uk/
- Platform: Windows (development), exports to Windows/Linux/Mac/Android/iOS

**Additional Tools:**
- Image editor (Aseprite, Photoshop, GIMP, Krita)
- Audio editor (Audacity for SFX)
- Music creation/editing software (optional)
- Text editor for scripting (AGS built-in or external like VS Code)

---

## Project Configuration

### Game Settings

**General Settings:**
- Game name: REWIND
- Resolution: [TBD - 320x200 / 640x400 / 640x480 / 1920x1080]
- Color depth: 32-bit (recommended for modern systems)
- Anti-aliasing: [Choose based on art style]
- Target platform: Windows (primary), Linux/Mac (secondary)

**Recommended for Retro Feel:**
- Resolution: 320x200 or 640x400
- Scaling filter: Nearest neighbor (pixelated look)
- Optional: CRT shader for authentic feel

**Game Speed:**
- FPS: 40 (AGS default, good for retro games)
- Walk speed: Medium (adjustable per character)
- Text display speed: Medium-slow (readable)

---

### Room Configuration

**Room Setup Template:**
```
Room Number: [X]
Name: [Location Name]
Resolution: [match game resolution]
Background: [filename.png]
Walkable areas: [define in AGS]
Hotspots: [list]
Objects: [list]
Characters present: [list]
Lighting: [day/evening/night]
```

**Room Numbering Convention:**
- 1-10: Core locations (Ray's Rewind, Tony's Apartment)
- 11-20: Transitional screens (Main Street, etc.)
- 21-30: Downtown locations (Library, Police, etc.)
- 31-40: Residential locations (Pinewood Heights, etc.)
- 41-50: Special/cutscene rooms
- 51-60: UI screens (menus, town map)

**Example:**
```
Room 1: Ray's Rewind - Main Floor
Room 2: Ray's Rewind - Back Office
Room 3: Tony's Apartment
Room 4: Main Street 1
Room 5: Main Street 2
Room 6: Side Street/Alley
```

---

## Character Setup

### Character Configuration

**Character Properties Template:**
```
Character Name: [Character]
Script name: c[Character] (e.g., cTony, cRay)
Starting room: [Room number]
Starting position: X: [X], Y: [Y]
Starting frame: [idle south]
Clickable: Yes/No
Diagonal loops: Yes/No (8-direction vs 4-direction)
Speech color: [R, G, B]
```

**Tony (Main Character - Player Controlled):**
```
Character Name: Tony
Script name: cTony
Starting room: 1 (Ray's Rewind)
Clickable: Yes (for inventory icon)
Movement: Player controlled
Speech color: Light blue/white
View loops needed:
- Loop 0: Idle South (front)
- Loop 1: Idle North (back)
- Loop 2: Idle East (right)
- Loop 3: Idle West (left)
- Loop 4: Walk South
- Loop 5: Walk North
- Loop 6: Walk East
- Loop 7: Walk West
- Loop 8+: Action animations (examine, use, etc.)
```

**Ray (NPC):**
```
Character Name: Ray
Script name: cRay
Starting room: 1 (Ray's Rewind)
Clickable: Yes
Movement: Scripted/waypoints
Speech color: Warm yellow/orange
View loops needed:
- Idle/standing (fewer directions)
- Walking (if needed)
- Action animations (talking, working)
```

---

## Scripting Reference

### Global Variables

**Track Game State:**
```ags
// Act progression
int currentAct = 1;  // 1, 2, or 3

// Evidence collection
int tapeSegmentsFound = 0;  // Counter: 0-6+
bool foundAlexPhoto = false;
bool accessedBackOffice = false;
bool bodyDiscovered = false;

// Suspect investigation
bool jamesCleared = false;
bool lindaCleared = false;
bool davidCleared = false;

// Final choice
bool confrontationTriggered = false;
int endingChoice = 0;  // 0=none, 1=justice, 2=mercy

// Time tracking
int timeOfDay = 1;  // 1=morning, 2=afternoon, 3=evening, 4=night
int dayNumber = 1;

// Inventory flags
bool hasPolaroidCamera = false;
bool hasQuarters = false;
bool hasBackOfficeKey = false;
```

**Evidence Board Items:**
```ags
// Track what's been added to evidence board
bool evidenceBoard_AlexPhoto = false;
bool evidenceBoard_Newspaper1974 = false;
bool evidenceBoard_TapeSegment1 = false;
bool evidenceBoard_RayConfession = false;
// etc.
```

---

### Inventory System

**Inventory Items Setup:**
```ags
// In Global Script header
// Inventory item script names:
// iVHSTape1, iVHSTape2, etc.
// iQuarters
// iPolaroidCamera
// iNotebook
// iSplicingTape
// iScrewdriver
// iPhotos (evidence photos)
```

**Inventory Functions:**
```ags
// Give item to player
player.AddInventory(iVHSTape1);

// Remove item
player.LoseInventory(iQuarters);

// Check if player has item
if (player.HasInventory(iPolaroidCamera)) {
  // Do something
}

// Use item on hotspot/object
function iScrewdriver_UseInv() {
  if (player.ActiveInventory == iScrewdriver) {
    // Scripted action
  }
}
```

---

### Dialogue System

**Dialogue Topics Setup:**
```ags
// In AGS Dialogue editor
// Create dialogue topics for each character

dRay_General
dRay_AboutStore
dRay_AboutPast
dRay_Confrontation

dJames_General
dJames_AboutAlex
dJames_AboutBusiness

// etc.
```

**Starting Dialogue:**
```ags
// In room script or character interaction
function cRay_Interact() {
  cRay.FaceCharacter(cTony);
  cTony.FaceCharacter(cRay);
  
  if (currentAct == 1) {
    dRay_General.Start();
  }
  else if (currentAct == 3 && confrontationTriggered) {
    dRay_Confrontation.Start();
  }
}
```

**Dialogue Options Based on State:**
```ags
// In dialogue script
@1  // Option number
if (tapeSegmentsFound >= 3) {
  option-on;  // Show this option
}
else {
  option-off;  // Hide this option
}
```

---

### Room Transitions

**Walking Between Rooms:**
```ags
// Hotspot interaction for exits
function hDoorEast_Interact() {
  player.Walk(exitX, exitY, eBlock, eWalkableAreas);
  player.ChangeRoom(2);  // Go to Room 2 (Back Office)
}
```

**With Fade Transition:**
```ags
function hDoorEast_Interact() {
  player.Walk(exitX, exitY, eBlock, eWalkableAreas);
  FadeOut(30);  // Fade to black (30 frames)
  player.ChangeRoom(2);
  FadeIn(30);   // Fade in from black
}
```

**With Custom Transition:**
```ags
function hDoorEast_Interact() {
  player.Walk(exitX, exitY, eBlock, eWalkableAreas);
  // Play door opening animation
  oDoor.SetView(vDoorOpen, 0);
  oDoor.Animate(0, 3, eOnce, eBlock);
  player.ChangeRoom(2);
}
```

---

### Driving Cutscenes

**Approach 1: Room with Animation:**
```ags
// Create special room for driving cutscene
// Room 50: Driving Cutscene

function room_Load() {
  // Set up cutscene
  player.LockView(vDrivingCutscene);
  
  // Play cutscene animation sequence
  oDashboard.SetView(vDashboard, 0);
  oDashboard.Animate(0, 5, eRepeat, eNoBlock);
  
  // Play driving music/sounds
  aCarEngine.Play();
  aRadio80s.Play();
  
  // Wait for cutscene duration
  Wait(240);  // 6 seconds at 40 FPS
  
  // Transition to destination
  player.UnlockView();
  player.ChangeRoom(destinationRoom);
}
```

**Approach 2: Overlay Animation:**
```ags
// Play over current room
function StartDrivingCutscene(int destinationRoom) {
  // Black screen
  Overlay* blackScreen = Overlay.CreateGraphical(0, 0, blackSpriteNumber, true);
  Wait(20);
  
  // Show driving animation
  Overlay* drivingOverlay = Overlay.CreateGraphical(0, 0, drivingAnimSprite, true);
  aCarEngine.Play();
  Wait(240);  // 6 seconds
  
  // Remove overlays
  drivingOverlay.Remove();
  blackScreen.Remove();
  
  // Change room
  player.ChangeRoom(destinationRoom);
}
```

---

### Mini-Games

#### VCR Analysis Mini-Game

**Setup:**
```ags
// Global variables
int vcrCurrentFrame = 0;
int vcrTotalFrames = 150;  // Total frames in footage
bool vcrPlaying = false;
```

**Room Setup (Back Office VCR Station):**
```ags
// Buttons as GUI or hotspots
function btnPlay_Click() {
  vcrPlaying = true;
  PlayVCRFootage();
}

function btnPause_Click() {
  vcrPlaying = false;
}

function btnFrameForward_Click() {
  vcrCurrentFrame++;
  if (vcrCurrentFrame > vcrTotalFrames) vcrCurrentFrame = vcrTotalFrames;
  UpdateVCRDisplay();
}

function btnFrameRewind_Click() {
  vcrCurrentFrame--;
  if (vcrCurrentFrame < 0) vcrCurrentFrame = 0;
  UpdateVCRDisplay();
}

function UpdateVCRDisplay() {
  // Update screen to show current frame
  oTVScreen.Graphic = vcrFrameSprites[vcrCurrentFrame];
  
  // Check if player found important frame
  if (vcrCurrentFrame == 75) {  // Important detail at frame 75
    if (!foundImportantDetail) {
      foundImportantDetail = true;
      Display("You notice something important in this frame!");
    }
  }
}
```

#### Microfiche Reader Mini-Game

**Setup:**
```ags
// Variables
int microficheCurrentDate = 0;  // Days from start date
int microficheTargetDate = 45;  // August 15 = 45 days from July 1
String months[12] = {"Jan", "Feb", "Mar", "Apr", "May", "Jun", 
                     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"};
```

**Navigation:**
```ags
function btnMicroficheForward_Click() {
  microficheCurrentDate++;
  UpdateMicroficheDisplay();
}

function btnMicroficheBack_Click() {
  microficheCurrentDate--;
  if (microficheCurrentDate < 0) microficheCurrentDate = 0;
  UpdateMicroficheDisplay();
}

function UpdateMicroficheDisplay() {
  // Calculate date
  int month = 7;  // July
  int day = 1 + microficheCurrentDate;
  if (day > 31) {
    month = 8;  // August
    day = day - 31;
  }
  
  // Update display
  lblDate.Text = String.Format("%s %d, 1974", months[month-1], day);
  
  // Check if found target article
  if (microficheCurrentDate == microficheTargetDate) {
    oMicroficheScreen.Graphic = articleFoundSprite;
    if (!foundAlexArticle) {
      foundAlexArticle = true;
      Display("You found the article about Alex's disappearance!");
    }
  }
  else {
    oMicroficheScreen.Graphic = blankNewspaperSprite;
  }
}
```

---

### Evidence Board System

**Setup in Tony's Apartment:**
```ags
// Objects for each evidence piece
// oBoardPhoto1, oBoardPhoto2, etc.
// oBoardString (connecting lines)

function UpdateEvidenceBoard() {
  // Show/hide evidence based on flags
  oBoardPhoto1.Visible = evidenceBoard_AlexPhoto;
  oBoardPhoto2.Visible = evidenceBoard_Newspaper1974;
  oBoardClip1.Visible = evidenceBoard_TapeSegment1;
  
  // Update connecting strings
  if (evidenceBoard_AlexPhoto && evidenceBoard_Newspaper1974) {
    oBoardString1.Visible = true;
  }
  
  // etc.
}

function hEvidenceBoard_Interact() {
  // Add current inventory item to board
  if (player.ActiveInventory == iPhotos) {
    evidenceBoard_Photos = true;
    UpdateEvidenceBoard();
    Display("You pin the photos to the evidence board.");
  }
}
```

---

### Time of Day System

**Implementation:**
```ags
// Global script
function AdvanceTime(int hours) {
  timeOfDay += hours;
  
  if (timeOfDay > 4) {
    timeOfDay = 1;  // Reset to morning
    dayNumber++;
  }
  
  UpdateLighting();
}

function UpdateLighting() {
  // Apply tint/overlay based on time
  if (IsGamePaused() == 0) {
    switch(timeOfDay) {
      case 1:  // Morning
        SetAmbientTint(255, 255, 220, 0, 100);  // Slight warm tint
        break;
      case 2:  // Afternoon
        SetAmbientTint(255, 255, 255, 0, 100);  // No tint
        break;
      case 3:  // Evening
        SetAmbientTint(255, 200, 150, 0, 100);  // Orange tint
        break;
      case 4:  // Night
        SetAmbientTint(100, 100, 150, 0, 100);  // Blue/dark tint
        break;
    }
  }
}

// Call when traveling
function TravelToLocation(int destinationRoom, int travelTime) {
  AdvanceTime(travelTime);  // Advance time by travel duration
  player.ChangeRoom(destinationRoom);
}
```

---

### Save System

**Auto-Save Points:**
```ags
// At key story moments
function AutoSave() {
  SaveGameSlot(99, "AutoSave");
}

// Call at chapter transitions
function room_AfterFadeIn() {
  if (currentAct == 2 && !autoSavedAct2) {
    AutoSave();
    autoSavedAct2 = true;
  }
}
```

**Manual Save:**
```ags
// AGS handles this through GUI, but can customize:
function btnSave_Click() {
  String saveName = Game.InputBox("Enter save name:");
  int slot = FindEmptySaveSlot();
  SaveGameSlot(slot, saveName);
}
```

---

### Choice System (Final Decision)

**Act 3 Climax:**
```ags
// In Ray's Rewind confrontation scene

function ShowFinalChoice() {
  // Present choice to player
  gChoiceGUI.Visible = true;
  
  // Two buttons visible
  btnJustice.Visible = true;  // "The phone is right there"
  btnMercy.Visible = true;    // "Alex's family deserves to know"
}

function btnJustice_Click() {
  endingChoice = 1;
  gChoiceGUI.Visible = false;
  PlayJusticeEnding();
}

function btnMercy_Click() {
  endingChoice = 2;
  gChoiceGUI.Visible = false;
  PlayMercyEnding();
}

function PlayJusticeEnding() {
  // Cutscene sequence
  player.Say("Ray, the phone is right there.");
  Wait(40);
  cRay.Say("I know.");
  Wait(40);
  // Ray walks to phone
  cRay.Walk(phoneX, phoneY, eBlock);
  cRay.Animate(loopUsePhone, 5, eOnce, eBlock);
  // Fade to police arrival
  FadeOut(60);
  player.ChangeRoom(rmJusticeEnding);
}

function PlayMercyEnding() {
  // Cutscene sequence
  player.Say("Alex's family deserves to know.");
  player.Say("You need to tell them yourself.");
  Wait(60);
  cRay.Say("And if I don't?");
  player.Say("Then I will. But I think you will. I think you're ready.");
  // Continue mercy ending sequence
  FadeOut(60);
  player.ChangeRoom(rmMercyEnding);
}
```

---

## Performance Optimization

### Tips for Smooth Performance

**Graphics:**
- Keep sprite sizes reasonable
- Use compression for larger backgrounds
- Reuse sprites/animations where possible
- Limit overlay usage (max 5-10 at once)

**Audio:**
- Use OGG format for music (smaller file size)
- Keep SFX short (< 5 seconds)
- Preload frequently used sounds
- Use audio channels efficiently

**Scripting:**
- Avoid repeatedly_execute_always unless necessary
- Use repeatedly_execute with checks
- Cache frequently accessed values
- Clean up overlays/objects when done

**Example Optimization:**
```ags
// Instead of this (checks every frame):
function repeatedly_execute() {
  if (player.Room == 1 && player.x > 300) {
    // Do something
  }
}

// Do this (only when needed):
function room_Load() {
  if (player.x > 300) {
    // Do something
  }
}
```

---

## Testing Checklist

### Functional Testing

**Act 1:**
- [ ] Can find all tape segments
- [ ] VCR interaction works
- [ ] Computer database search works
- [ ] Evidence board updates correctly
- [ ] Alex photo discovery triggers

**Act 2:**
- [ ] Library microfiche puzzle works
- [ ] All suspects can be investigated
- [ ] Dialogue trees function correctly
- [ ] Anonymous tip works (both methods)
- [ ] Funeral scene plays correctly
- [ ] All clues discoverable

**Act 3:**
- [ ] Evidence assembly works
- [ ] Confrontation triggers correctly
- [ ] Both endings accessible
- [ ] Both endings play completely
- [ ] Credits roll

**General:**
- [ ] All rooms accessible
- [ ] All hotspots clickable
- [ ] No walkable area gaps
- [ ] Inventory system works
- [ ] Save/load functions
- [ ] No script errors
- [ ] Music/SFX play correctly
- [ ] Time system works
- [ ] Transitions smooth

---

## Build & Distribution

### Creating Final Build

**AGS Build Process:**
1. File > Make EXE
2. Choose options:
   - Split resource files (Yes for large games)
   - Include debug info (No for release)
3. Build for multiple platforms:
   - Windows EXE
   - Linux/Mac (via Wine or native)
   - Android/iOS (if applicable)

**Files to Include:**
- Game executable
- Audio.vox (audio resources)
- Speech.vox (if voice acting)
- Game data files
- winsetup.exe (for Windows)
- README.txt
- CREDITS.txt

### Distribution Platforms

**Potential Platforms:**
- Steam
- GOG
- Itch.io
- Humble Bundle
- Direct download from website

**Requirements:**
- Game trailer/screenshots
- Store description
- System requirements
- Age rating (if needed)
- Price point

---

## Troubleshooting Common Issues

### AGS-Specific Issues

**Problem: Character walks through walls**
- Solution: Check walkable areas in room editor
- Ensure walkable areas don't overlap unwalkable zones

**Problem: Hotspots not clickable**
- Solution: Verify hotspot is above priority 0
- Check if hotspot is enabled in script
- Ensure cursor over correct area

**Problem: Room transitions janky**
- Solution: Use FadeOut/FadeIn
- Ensure player.Walk completes before changing rooms
- Use eBlock parameter

**Problem: Dialogue not appearing**
- Solution: Check speech color isn't same as background
- Verify dialogue files exist
- Check character speech view is set

**Problem: Inventory not working**
- Solution: Verify inventory item exists in editor
- Check script name matches
- Ensure cursor modes set correctly

**Problem: Audio not playing**
- Solution: Check file format (OGG/WAV)
- Verify audio channel not already in use
- Check audio cache size in settings
- Ensure audio files in correct folder

---

## Resources & Documentation

### Official AGS Resources
- AGS Manual: https://www.adventuregamestudio.co.uk/manual/
- AGS Forums: https://www.adventuregamestudio.co.uk/forums/
- AGS Wiki: http://www.adventuregamestudio.co.uk/wiki/

### Scripting References
- AGS Script API: In AGS Editor Help menu
- Example games: Available in AGS installation
- Template games: Good starting points

### Community Resources
- AGS Discord server
- AGS subreddit: r/adventuregames
- YouTube tutorials
- Example projects on GitHub

---

## Version Control

### Using Git for AGS Projects

**Recommended Structure:**
```
/RewindGame
  /.git
  /Compiled
  /Project
    Game.agf (AGS project file)
    /Rooms
    /Characters
    /Scripts
  /Assets
    /Graphics
    /Audio
  README.md
```

**What to Track:**
- .agf project file
- Room files (.crm)
- Scripts (.asc, .ash)
- Asset source files

**What to Ignore (.gitignore):**
```
Compiled/
*.exe
*.dat
*.vox
*.ags
Backup/
```

**Commit Messages:**
- "Added Room 5: Main Street 2"
- "Implemented VCR mini-game"
- "Fixed: Walking through walls in Ray's store"

---

*Document Version: 1.0*  
*Last Updated: [Current Date]*