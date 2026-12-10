-- Client entry point. Input, camera, UI and local feel live here.
-- Support keyboard, controller and touch from the start.
-- Each module starts inside pcall: one start-up error must not remove the whole UI.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

-- Feature modules that are children of this script, started in this order.
-- Each module returns a table with a Start() function.
local ORDER = {}

for _, name in ORDER do
	local moduleScript = script:FindFirstChild(name)
	if not moduleScript then
		warn(`[Client] missing module {name}`)
		continue
	end
	local ok, err = pcall(function()
		require(moduleScript).Start()
	end)
	if not ok then
		warn(`[Client] {name} failed to start: {err}`)
	end
end

print(`[Client] {Config.GameName} started`)
