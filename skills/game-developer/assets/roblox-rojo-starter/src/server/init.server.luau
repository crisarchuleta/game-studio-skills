-- Server entry point. Keep this small: require each system and start it in order.
-- The server decides money, damage, progress and purchases.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage.Shared.Config)

-- Feature modules that are children of this script, started in this order.
-- Each module returns a table with a Start() function.
local ORDER = {}

for _, name in ORDER do
	local moduleScript = script:FindFirstChild(name)
	if not moduleScript then
		warn(`[Server] missing module {name}`)
		continue
	end
	local ok, err = pcall(function()
		require(moduleScript).Start()
	end)
	if not ok then
		warn(`[Server] {name} failed to start: {err}`)
	end
end

print(`[Server] {Config.GameName} started`)
