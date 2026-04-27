def handleSubmission(session, name, data, formContext, sessionContext, retry):
	response = API.Themes.updateTheme(
		name = formContext["themeName"],
		signature = formContext["signature"], 
		enabled = data["themeEnable"] if "themeEnable" in data else None, 
		description = data["themeDescription"] if "themeDescription" in data else None, 
		entrypoint = data["themeEntrypoint"] if "themeEntrypoint" in data else None
	)
	
	logger = system.util.getLogger("EditTheme")
	logger.info(str(response.getText()))
	
	system.perspective.sendMessage(messageType = "RefreshThemeList", payload = {}, scope = "session")
	
	result = {"success": response.isGood()}
	result