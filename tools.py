from crewai_tools import YoutubeChannelSearchTool

# Intialise tool with specific channel her it will be around global waming and pollution so choosing @ThinkSchool
# Note: Using the full URL instead of just the handle to avoid a Windows path parsing bug in the tool
yt_tool = YoutubeChannelSearchTool(youtube_channel_handle='https://www.youtube.com/@ThinkSchool')
