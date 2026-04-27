def handleSubmission(session, name, data, formContext, sessionContext, retry):
	result = {"success": False}
	
	# Send the request to create a new custom theme
	response = API.Themes.createTheme(name = data["themeName"], enabled = data["themeEnable"], description = data["themeDescription"], entrypoint = data["themeEntrypoint"])
	
	if response.isGood():
		content = "@import \"./" + data["themeBase"] + "/index.css\""
		signature = response.getJson()["changes"][0]["newSignature"] 
		
		# If the custom theme creation was successful, create the entrypoint data file, with the import from the base theme
		response = API.Themes.updateThemeDataFile(name = data["themeName"], filename = data["themeEntrypoint"], signature = signature, content = content)
		
		result = {"success": response.isGood()}
	
	system.perspective.sendMessage(messageType = "RefreshThemeList", payload = {}, scope = "session")
	
	result