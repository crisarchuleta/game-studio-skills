-- Every tunable number lives here. Server and client both read it.
-- Never put secrets (redeem codes, admin keys) here: clients can read this module.
local Config = {}

Config.GameName = "My Game"
Config.MaxPlayers = 12 -- also set Max Players in Game Settings to match

-- Developer products and game passes. Keep the price label next to the ID;
-- Roblox charges whatever the Creator Hub says. ID 0 shows as "Soon" in the store.
Config.Products = {
	-- CashSmall = { Id = 0, Price = 25, Label = "Small cash pack" },
}

-- Studio-only test shortcuts. Always combined with RunService:IsStudio().
Config.Studio = {
	UnlockEverything = false,
	FreeStore = false,
}

return Config
