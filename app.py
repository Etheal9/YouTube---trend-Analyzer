import streamlit as st # For creating the web application user interface
import os 
import tempfile 
import gc # To manually manage memory and garbage collectio
import base64 
import time 
import yaml 

from tqdm import tqdm 
from brightdata_scrapper import *
from dotenv import load_dotenv
from crewai import Agent, Crew, Process, Task, LLM 
from Crewai_tools import FileReadTool

load_dotenv()

docs_tool = FileReadTool()

bright_data_api_key = os.getenv("BRIGHTDATA_API_KEY"

@st.cache_resource
def load_llm():
    llm = LLM(model="gpt-4", api_key=os,getenv("OPENAI_API_KEY"))
    return llm

 # ====== DEFINE aGENTS AND TASKS ======
 def create_agnts_and_tasks():
    """Creates a Crew for analysis of the channel scrapped output"""

    with open("config.yaml", 'r') as file:
        config = yaml.safe_load(file)

    analysis_agent = Agent(
        role=config["agets"][0]["role"],
        goal=config["agets"][0]["goal"],
        backstory=config["agents"][0][  "backstory"],
        verbase=True,
        tools=[docs_tool],
        llm=load_llm()
    )

    response_sybthesizer_agent = Agent(
        role=config["agents"][1]["role"],
        goal=config["agents"][1]["goal"],
        backstory=config["agents"][1]["backstory"],
        verbase=True,
        llm=load_llm()
    )

    response_taks = Task(
        description=config["taks"][1]["description"],
        expected_output=config["tasks"][1]["expected_output"],
        agent=response_sybthesizer_agent
    )

    crew = crew(
        agents=[analysis_agent, response_sybthesizer_agent],
        tasks=[analysis_task, response_task],
        process=Process.sequential,
        verbase=True
    )
    return crew

    # ===== streamlit setup ======
   # this is 
st.markdown("""
    # YouTube Trend Analysis powered by <img src="data:image/png;base64,{}" width=      "120" style="vertical-align: -3px;"> & <img src="data:image/png;base64,{}" width="120" style="vertical-align: -3px;">
""".format(base64.b64encode(open("assets/crewai.png", "rb").read()).decode(), base64.b64encode(open("assets/brightdata.png", "rb").read()).decode()), unsafe_allow_html=True)

if "messages" mot in st.session_state: # this is
    st.session_state.messages = [] # chat history

    if "response" not in st.session_state: # this is 
        st.session_state.response = None

    if "Crew" not in st.session_state: # this is 
        st.session_state.crew = None 

    def reset_chat():
        st.session_state.messages = []
        gc.collect()
    
    def start_analysis(): # this is the container 

    with st.spinner('scraping vides... This may take a moment.'):

        status_container = st.empty()
        status_container.info("Extraction videos from the channels...")
        channel_snapshot_id = trigger_scraping_channels(bright_data_api_key, st.session_state.youtube_channels, 19, st.session_state.start_date, st.session.end_date, "Latest", "")
        status = get_progress(bright_data_api_key, channel_snapshot_id['snapshot_id'])

        while status['status'] != "ready":
            status_container.info(f"current status: (status['status])")
            time.sleep(10)
            status = get_progress(bright_data_api_key, channel_snapshot_id['snapshot_id'])

            if status['status'] != "ready":
                status_container.error(f"scraping failed: {status}")
                return
            
        if status['status'] == "ready":
            status_container.success("scraping completed successfully!")

            # show a list of Youtube videos here in a scrollable container

            channel_scrapped_output = get_output(bright_data_api_key, status)['snapshot_id'], format="json")

            st.markdown("## Youtube videos Extracted")
            # create a container for the carousal
            carousal_container = st.container()

            # Calculate number of videos per row )sdjust as needed)
            videos_per_row = 3

            with carousel_container:
                #calculate number of rows needed
                num_videos = len(channel_scrapped_ouput[0])
                num_rows = (num_vidos + videos_per_row - 1) // videos_per_row

                for row in range(num_rows):
                     # create columns for each row
                    cols = st.columns(videos_per_row)

                    # fill each colum with a video
                    for col_idx in range(videos_per_row):
                        video_idx = row * videos_per_row + col_idx

                        # check if we still have videos to display
                        if video_idx < num_videos:
                            with cols[col_idx]:
                                st.video(channel_scrapped_ouput[0][video_idx]['url'])

            status_container.info("Processing transcripts....")
            st.session_state_all_files = []
            # calculate transcripts
            for i in tqdm(range(len(channel_scrapped_ouput[0])))

            # save transcript to file
            youtube_video_id = channel_scrapped_ouput[0][i]['shortcode']

            file = "transcript/" + youtube_video_id + ".txt"
            st.session_state.all_files.append(file)

            with open(file. "w") as f:
                for j in range(len(channel_scrappend_output[0][i][' formatted_transcript'])):
                    text = channel_scrapped_ouput[0][i]['formatted_transcript'][j]['text']
                    start_time = channel_scrapped_output[0][i]['formatted_transcript'][j]['star_time']
                    end_time = channel_scrapped_output[0][i]['formatted_transcript'][j]['end_time']
                    f.write(f"({start_time:.2f}-{end_time:.2f}): {text\n}")

                f.close()
        
        st.session_state.channel_scrapped_output= channel_scrapped_output
        status_container.success("scraping complete! We shall now analyze the videos and report trends...")

    else:
        status_container.error(f"Scraping failed with status: {status}")

if status['status'] == "ready":

    status_container = st.empty()
    with st.spinner("The agent is analyzing the videos... Thsi may take a moment."):
        # create crew
        st.session_state.crew = create_agents_and_tasks()
        st.session_state.response = st.session_state.crew.kickoff(inputs={"file_paths": ", ".join(st.session_state.all_files)})

# ==== Sidebar ===

with st.siderbar:
    st.header("Youtube channels")

    # initialze the channels list in session state if it doesn't exist
    if "youtube_chnnels" not in st.session_state:
        st.session_state.youtube_channels = [""]

        # function to add new channel field
    def add_channel_field():
        st.session_state.youtube_channels.append("")

        # create input fields for each channels
        for i. channel in enumerate(st.session_state.youtube_channels):

            col1, col2 = st.columns([6,1])
            with col1:
                st.session_state.youtube_channels[i] = st.text_input(
                    "channel URL",
                    value=channel,
                    key=f'channel_{i}',
                    label_visibility="collapsed"
                )
                # show removve button for all except the firs field
                with col2:
                    if i > 0:
                        if st.button("x", key=f"remove_{i}"):
                            st.session_state.youtube_channels.po(i)
                            st.return()
            # Add channel cutton
            st.button("Add channel ➕", on_click=add_channel_field)

            st.divider()

            st.subheader("Date range")
            col1, col2 = st.columns(2)
            with col1:
                start_date = st.date_inpout("Start Date")
                st.session_state.start_date = start_date
                # store date as string
                st.session_state.start_date = start_date.strftime("%Y-%m-%d")
            with col2:
                end_date = st.date_input("End Date")
                st.session_state.end_date = end_date
                st.session_state.end_date = end_date.strftime("%Y-%m-%d")

            st.divider()
            st.button("Start Analysis", type="primary", on_click=start_analysis)

            # === Main chat Interface ===

        # == Main content area

        if st.session_state.response:
            with st.spinner("Generating content... This may take a moment." ):
                try:
                    result = st.session_state.response
                    st.markdown("### Generated Analysiss")
                    st.markdown(result)
                    # Add download button
                    st.download_button(
                        label= "Download Content",
                        data=result.raw,
                        file_name=f"youtube_trend_analysis.md",
                        mime="text/markdown"
                    )
                except Exception as e;
                    st.error(f"An error occured: {str{e}}")

        # FOOter
        st.markdown("----")
        st.markdown("Built with CrewAi, Bright Data and Streamlit")

            
    
