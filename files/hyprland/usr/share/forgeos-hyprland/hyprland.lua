-- ForgeOS. Personal settings can go in ~/.config/hypr/local.lua.
hl.monitor({output="",mode="preferred",position="auto",scale="auto"})
hl.config({
    misc={disable_hyprland_logo=true},
    general={gaps_in=5,gaps_out=10,border_size=2,layout="dwindle",
        col={active_border="rgba(96bbdaff)",inactive_border="rgba(39434eff)"}},
    decoration={rounding=8},
    input={follow_mouse=1,touchpad={natural_scroll=true}}
})
local dir="/usr/share/forgeos-hyprland/"
hl.on("hyprland.start",function()
    hl.exec_cmd("dbus-update-activation-environment --systemd WAYLAND_DISPLAY XDG_CURRENT_DESKTOP XDG_SESSION_TYPE")
    hl.exec_cmd("swaybg -m fill -i /usr/share/wallpapers/ForgeOS/contents/images/3840x2160.jpg")
    hl.exec_cmd("waybar -c "..dir.."waybar.json -s "..dir.."waybar.css")
    hl.exec_cmd("/usr/libexec/kf6/polkit-kde-authentication-agent-1")
    hl.exec_cmd("mako")
    hl.exec_cmd("hypridle -c "..dir.."hypridle.conf")
    hl.exec_cmd("forgeos-welcome")
end)
local shortcuts = {
    Return="konsole", D="wofi --show drun", H="forgeos-hub", E="dolphin",
    L="hyprlock", ["SHIFT + S"]="grim -g \"$(slurp)\" - | wl-copy",
    ["SHIFT + E"]="hyprctl dispatch 'hl.dsp.exit()'"
}
for key,cmd in pairs(shortcuts) do hl.bind("SUPER + "..key,hl.dsp.exec_cmd(cmd)) end
hl.bind("SUPER + Q",hl.dsp.window.close())
hl.bind("SUPER + Space",hl.dsp.window.float({action="toggle"}))
hl.bind("SUPER + F",hl.dsp.window.fullscreen())
for _,direction in ipairs({"left","right","up","down"}) do
    hl.bind("SUPER + "..direction,hl.dsp.focus({direction=direction}))
end
for i=1,9 do
    hl.bind("SUPER + "..i,hl.dsp.focus({workspace=i}))
    hl.bind("SUPER + SHIFT + "..i,hl.dsp.window.move({workspace=i}))
end
hl.bind("SUPER + mouse:272",hl.dsp.window.drag(),{mouse=true})
hl.bind("SUPER + mouse:273",hl.dsp.window.resize(),{mouse=true})
local custom=os.getenv("HOME").."/.config/hypr/local.lua"
local f=io.open(custom,"r")
if f then f:close(); dofile(custom) end
