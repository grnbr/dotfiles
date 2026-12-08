-- Ref https://wiki.hypr.land/Configuring/Basics/Workspace-Rules/
-- "Smart gaps" / "No gaps when only"
-- uncomment all if you wish to use that.
-- hl.workspace_rule({ workspace = "w[tv1]", gaps_out = 0, gaps_in = 0 })
-- hl.workspace_rule({ workspace = "f[1]",   gaps_out = 0, gaps_in = 0 })
-- hl.window_rule({
--     name  = "no-gaps-wtv1",
--     match = { float = false, workspace = "w[tv1]" },
--     border_size = 0,
--     rounding    = 0,
-- })
-- hl.window_rule({
--     name  = "no-gaps-f1",
--     match = { float = false, workspace = "f[1]" },
--     border_size = 0,
--     rounding    = 0,
-- })

hl.workspace_rule({
	workspace = "1",
	layout = "monocle",
})

hl.workspace_rule({
	workspace = "10",
	layout = "monocle",
})

local suppressMaximizeRule = hl.window_rule({
	-- Ignore maximize requests from all apps. You'll probably like this.
	name = "suppress-maximize-events",
	match = { class = ".*" },

	suppress_event = "maximize",
})
-- suppressMaximizeRule:set_enabled(false)

hl.window_rule({
	-- Fix some dragging issues with XWayland
	name = "fix-xwayland-drags",
	match = {
		class = "^$",
		title = "^$",
		xwayland = true,
		float = true,
		fullscreen = false,
		pin = false,
	},

	no_focus = true,
})

-- Layer rules also return a handle.
-- local overlayLayerRule = hl.layer_rule({
--     name  = "no-anim-overlay",
--     match = { namespace = "^my-overlay$" },
--     no_anim = true,
-- })
-- overlayLayerRule:set_enabled(false)

-- Hyprland-run windowrule
hl.window_rule({
	name = "move-hyprland-run",
	match = { class = "hyprland-run" },

	move = "20 monitor_h-120",
	float = true,
})

hl.window_rule({
	match = {
		class = "org.telegram.desktop|discord",
	},
	workspace = "8",
	no_initial_focus = true,
})

hl.window_rule({
	match = {
		class = "org.telegram.desktop",
		title = "Media viewer",
	},
	float = true,
	size = { "monitor_w * 0.7", "monitor_h * 0.7" },
	fullscreen = false,
	-- focus_on_activate = true,
	-- stay_focused = true,
	no_initial_focus = false,
})

hl.window_rule({
	match = {
		class = "xyz.safeworlds.hiit",
	},
	float = true,
	pin = true,
})

hl.window_rule({
	match = {
		class = "^floating-terminal$|com.gabm.satty|Bitwarden",
	},
	float = true,
	center = true,
	size = { "monitor_w * 0.7", "monitor_h * 0.7" },
	-- opacity = "1.0 override 0.4 override",
	-- no_blur = true
})

hl.window_rule({
	name = "opaque-apps",
	match = { class = "^(org\\.pwmt\\.zathura|mpv)$" },
	opacity = "1.0 override 1.0 override",
})
-- windowrulev2 = float, class:^(floating-terminal)$
-- windowrulev2 = size 30% 30%, class:^(floating-terminal)$
-- windowrulev2 = center, class:^(floating-terminal)$
