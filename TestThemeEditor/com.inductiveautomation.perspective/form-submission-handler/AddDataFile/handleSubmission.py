def handleSubmission(session, name, data, formContext, sessionContext, retry):
	response = API.Themes.updateThemeDataFile(
		name = formContext["themeName"], 
		filename = data["filename"], 
		signature = formContext["signature"], 
		content = data["content"]
	)
	
	system.perspective.sendMessage(messageType = "RefreshThemeList", payload = {}, scope = "session")
	
	result = {"success": response.isGood()}
	result