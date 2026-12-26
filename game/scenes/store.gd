extends Node2D
## Ray's Rewind, main floor. Click or tap an object to hear what Tony thinks.

const DEFAULT_PROMPT := "Click something to look at it"

## Checked in order, so small things in front come before big things behind.
const HOTSPOTS := [
	{"name": "Gumball machine", "rect": Rect2(288, 560, 84, 240), "line": "Ten cents a gumball. The blue ones have been in there since we opened."},
	{"name": "Cactus", "rect": Rect2(548, 550, 50, 56), "line": "Ray's cactus. It thrives on neglect. We have that in common."},
	{"name": "Umbrella stand", "rect": Rect2(428, 624, 54, 176), "line": "Lost and found, umbrella division."},
	{"name": "Returns box", "rect": Rect2(510, 662, 124, 138), "line": "The returns box. Half of what's in there is overdue. The other half isn't ours."},
	{"name": "Bargain bin", "rect": Rect2(716, 816, 348, 126), "line": "Previously viewed, $4.99. Some of these were previously viewed for a reason."},
	{"name": "Rental computer", "rect": Rect2(1184, 524, 146, 164), "line": "The rental system. Two colors: green, and slightly less green."},
	{"name": "Returned tapes", "rect": Rect2(1340, 596, 92, 82), "line": "Tonight's returns. I should check these before they go back on the shelf."},
	{"name": "Lamp", "rect": Rect2(1420, 554, 60, 112), "line": "Ray says it makes the place feel like a living room. He's not wrong."},
	{"name": "Tape rewinder", "rect": Rect2(1456, 634, 116, 52), "line": "A tape rewinder shaped like a sports car. Zero to rewound in ninety seconds."},
	{"name": "Cash register", "rect": Rect2(1560, 546, 112, 118), "line": "Two-fifty a night. Fifty cents more if you're not kind and don't rewind."},
	{"name": "Ray's mug", "rect": Rect2(1672, 636, 32, 34), "line": "Ray's coffee. Still warm. He never finishes a cup."},
	{"name": "Boom box", "rect": Rect2(1236, 392, 150, 82), "line": "Ray controls the store music. That's the closest thing we have to a rule."},
	{"name": "Trophy", "rect": Rect2(1552, 420, 46, 54), "line": "Second place, 1987 Main Street chili cook-off. Ray wants a recount."},
	{"name": "LASER COP II poster", "rect": Rect2(1221, 191, 138, 196), "line": "Laser Cop II. The first one had a plot. They fixed that."},
	{"name": "MALL ZOMBIES poster", "rect": Rect2(1379, 191, 138, 196), "line": "Mall Zombies. More realistic than the last time I went to the mall."},
	{"name": "LAST SUMMER poster", "rect": Rect2(1537, 191, 114, 196), "line": "Last Summer. I always meant to watch that one. Never felt like the right night."},
	{"name": "Clock", "rect": Rect2(1755, 124, 72, 72), "line": "Almost eleven. Closing time was an hour ago."},
	{"name": "Office door", "rect": Rect2(1696, 206, 190, 594), "line": "The back office. Ray keeps it locked. Says it's a mess back there."},
	{"name": "Counter", "rect": Rect2(1150, 640, 566, 224), "line": "Be kind, please rewind. Words to live by."},
	{"name": "Comedy shelf", "rect": Rect2(662, 232, 248, 580), "line": "Comedy. Our busiest section, and the most fingerprints per tape."},
	{"name": "Horror shelf", "rect": Rect2(912, 232, 248, 580), "line": "Horror. Alphabetical, because we're not monsters."},
	{"name": "Window", "rect": Rect2(268, 196, 372, 412), "line": "Quiet night. Even the Pixel Palace is winding down."},
	{"name": "Front door", "rect": Rect2(46, 188, 196, 612), "line": "Locked up for the night. Just me and four thousand tapes."},
]

var _speech_tween: Tween

@onready var _prompt: Label = $Prompt
@onready var _speech: PanelContainer = $Speech
@onready var _line: Label = $Speech/Line


func _ready() -> void:
	var box := StyleBoxFlat.new()
	box.bg_color = Color(0.03, 0.05, 0.08, 0.86)
	box.set_corner_radius_all(10)
	box.set_content_margin_all(18)
	_speech.add_theme_stylebox_override("panel", box)
	_prompt.text = DEFAULT_PROMPT


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseMotion:
		_show_name(_hotspot_at(event.position))
	elif event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		var hotspot := _hotspot_at(event.position)
		_show_name(hotspot)
		if hotspot.is_empty():
			_speech.hide()
		else:
			say(hotspot.line)
	elif event is InputEventKey and event.pressed and event.keycode == KEY_F:
		_toggle_fullscreen()


func say(text: String) -> void:
	_line.text = text
	_speech.show()
	if _speech_tween:
		_speech_tween.kill()
	_speech_tween = create_tween()
	_speech_tween.tween_interval(2.5 + text.length() * 0.05)
	_speech_tween.tween_callback(_speech.hide)


func _hotspot_at(point: Vector2) -> Dictionary:
	for hotspot in HOTSPOTS:
		if hotspot.rect.has_point(point):
			return hotspot
	return {}


func _show_name(hotspot: Dictionary) -> void:
	_prompt.text = hotspot.get("name", DEFAULT_PROMPT)
	Input.set_default_cursor_shape(Input.CURSOR_ARROW if hotspot.is_empty() else Input.CURSOR_POINTING_HAND)


func _toggle_fullscreen() -> void:
	var is_full := DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN
	DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED if is_full else DisplayServer.WINDOW_MODE_FULLSCREEN)
