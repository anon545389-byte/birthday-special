import streamlit as st
import time
import random

# 1. Page Config
st.set_page_config(page_title="System Update", page_icon="⚙️", layout="centered")

# 2. Advanced CSS
style = """
    <style>
    #MainMenu, footer, header {visibility: hidden;}
    .stApp { background-color: #000000; transition: background-color 1.5s ease-in-out; }
    div[data-testid="stCheckbox"], .stCheckbox { display: none !important; visibility: hidden !important; height: 0px !important; }
    .android-text { color: #3ddc84; font-family: 'Courier New', monospace; text-align: center; text-transform: uppercase; letter-spacing: 1px; }
    .birthday-title { color: #4A148C; font-family: 'Helvetica Neue', sans-serif; font-weight: 900; font-size: calc(2.5rem + 1.5vw); text-align: center; }
    .glass-card { background: rgba(255, 255, 255, 0.25); border-radius: 20px; padding: 25px; text-align: center; border: 1px solid rgba(255, 255, 255, 0.4); backdrop-filter: blur(10px); }
    </style>
    """
st.markdown(style, unsafe_allow_html=True)

# 3. Session State
if 'started' not in st.session_state:
    st.session_state.started = False

# 4. PRE-UPDATE SCREEN
if not st.session_state.started:
    intro_container = st.empty()
    with intro_container.container():
        st.markdown('<div style="height: 100px;"></div>', unsafe_allow_html=True)
        # Custom Icon/Logo
        st.markdown("<h1 style='text-align:center; font-size: 80px;'>🎮</h1>", unsafe_allow_html=True)
        
        st.markdown("<h2 style='color:white; text-align:center; font-family:sans-serif;'>Lobby is Waiting...</h2>", unsafe_allow_html=True)
        
        st.markdown("""
            <p style='color:#3ddc84; text-align:center; font-family:monospace; font-size:1.1rem;'>
                PROTOCOL: RIYA_BDAY_2026<br>
                STATUS: PENDING INSTALLATION
            </p>
            <p style='color:#666; text-align:center; font-family:sans-serif; font-size:0.9rem;'>
                Warning: This patch contains 100% pure sibling roasting <br>and unauthorized levels of cake.
            </p>
        """, unsafe_allow_html=True)
        
        st.write("---")
        
        # New "Gamer Style" Button
        html_button = """
            <div style="display: flex; justify-content: center; flex-direction: column; align-items: center;">
                <button id="update-btn" style="background-color: #3ddc84; color: black; border: none; padding: 20px 50px; border-radius: 50px; font-family: sans-serif; cursor: pointer; font-weight: bold; font-size: 1.2rem; box-shadow: 0 0 20px rgba(61, 220, 132, 0.4);">
                    ENTER THE LOBBY 🚀
                </button>
                <p style="color: #444; margin-top: 15px; font-size: 0.8rem;">[ Click to start your Birthday Patch ]</p>
            </div>
            <script>
            var btn = window.parent.document.getElementById('update-btn');
            if(!btn) { btn = document.getElementById('update-btn'); }
            btn.addEventListener('click', function() {
                var doc = window.parent.document.documentElement;
                if (doc.requestFullscreen) { doc.requestFullscreen(); }
                var checkbox = window.parent.document.querySelector('input[type="checkbox"]');
                if (checkbox) { checkbox.click(); }
            });
            </script>
        """
        st.components.v1.html(html_button, height=180)
        if st.checkbox("handshake", key="started_check"):
            st.session_state.started = True
            st.rerun()

# 5. THE UPDATING SEQUENCE
else:
    main_placeholder = st.empty()
    with main_placeholder.container():
        st.markdown('<div style="height: 80px;"></div>', unsafe_allow_html=True)
        st.markdown('<p class="android-text" style="font-size:1.5rem;">SYSTEM RECOVERY IN PROGRESS</p>', unsafe_allow_html=True)
        main_bar = st.progress(0)
        
        col1, col2 = st.columns([1.2, 1])
        with col1:
            st.markdown('<p class="android-text" style="text-align:left; color:#666;">> BROTHER_LOGS</p>', unsafe_allow_html=True)
            log_status = st.empty()
        with col2:
            st.markdown('<p class="android-text" style="text-align:left; color:#666;">> SENSORS_SCAN</p>', unsafe_allow_html=True)
            sensor_box = st.empty()

        st.markdown("---")
        st.markdown('<p class="android-text" style="text-align:left; color:#444; font-size:0.7rem;">> LIVE_WHATSAPP_LEAK</p>', unsafe_allow_html=True)
        chat_box = st.empty()

        # Define Pools
        piyush_pool = [
            "Piyush: Verifying encrypted birthday packets...",
            "Piyush: Syncing 'Best Brother' protocols...",
            "Piyush: Scanning for unauthorized frowning...",
            "Piyush: Calibrating sister-defense systems...",
            "Piyush: Installing 'Chocolate-Gifting' driver...",
            "Piyush: Bypassing 'Pocket-Money' encryption...",
            "Piyush: Overclocking 'Happiness_Core'...",
            "Piyush: Deleting 'Angry_Face.jpg' from database...",
            "Piyush: Loading: 'Favorite_Sister_v2026'...",
            "Piyush: Refreshing 'Sibling_Love' cache...",
            "Piyush: Scanning for hidden birthday gifts...",
            "Piyush: Patching 'Stay_Cool_Always' module...",
            "Piyush: Initializing 'Infinite_Patience' for brothers...",
            "Piyush: Connecting to 'Birthday_Vibes' cloud...",
            "Piyush: Optimizing 'Sassy_Comments' filter...",
            "Piyush: Updating 'Coolest_Sister' firmware...",
            "Piyush: Running 'Anti-Aging' script (v20.26)...",
            "Piyush: Downloading 'Unlimited_Blessings.pkg'...",
            "Piyush: Locking 'Forever_Young' partition...",
            "Piyush: Syncing heartbeat with 'Party_Mode'..."
        ]
        kunal_pool = [
            "Kunal: Optimizing 'Sister-Intelligence' module...",
            "Kunal: Deleting 'Old_Age_2025' temp files...",
            "Kunal: Patching: 'Always_Right_Protocol' v2.0...",
            "Kunal: Optimizing 'Shopping-Spree' budget...",
            "Kunal: Analyzing 'Annoying_Brother' logs (0 found)...",
            "Kunal: Formatting 'Past_Arguments' partition...",
            "Kunal: Injecting 'Extra_Beauty' into system...",
            "Kunal: Running 'Brotherly_Advice' cleanup...",
            "Kunal: Extracting 'Sweetness_Factor' to 100%...",
            "Kunal: Verifying 'Queen_of_the_House' license...",
            "Kunal: Updating 'Morning_Mood' stabilizer...",
            "Kunal: Scanning for 'Gift_Expectations'...",
            "Kunal: Applying 'No_Work_Today' override...",
            "Kunal: Compiling 'Sister_Success_Story'...",
            "Kunal: Setting 'Style_Quotient' to Maximum...",
            "Kunal: Removing 'Monday_Blues' from kernel...",
            "Kunal: Hardcoding 'Lifetime_Happiness'...",
            "Kunal: Detecting 'Best_Sister'... Match Found!",
            "Kunal: Upgrading 'Wisdom_Chip' (Birthday Edition)...",
            "Kunal: Validating 'Heart_of_Gold' hardware..."
        ]
        gaurav_pool = [
            "Gaurav: Overriding 'I-have-nothing-to-wear' error... (4,000 clothes found)",
            "Gaurav: Attempting to find 'Logic' in Sister's last argument... [FAILED]",
            "Gaurav: Installing 'Real-Talk' patch: You're still the favorite (don't tell the others)",
            "Gaurav: Deleting 'Old_Age_2025' temp files...",
            "Gaurav: Applying 'Unlimited Cake' permission...",
            "Gaurav: Encrypting secret birthday surprises...",
            "Gaurav: Flushing 'Homework_Stress' cache...",
            "Gaurav: Scanning memory... Result: 100% Favorite Sister found...",
            "Gaurav: Loading 'Pizza_Party' backend...",
            "Gaurav: Deploying 'Birthday_Celebration' bot...",
            "Gaurav: Verifying 'Master_of_Selfies' status...",
            "Gaurav: Cleaning 'Boring_Day' directory...",
            "Gaurav: Activating 'Party_Hard' mode...",
            "Gaurav: Fetching 'Brotherly_Protection' pack...",
            "Gaurav: Running 'Glow_Up' optimization...",
            "Gaurav: Checking 'Cake_Inventory'... All Good.",
            "Gaurav: Resetting 'Year_Counter' to 18...",
            "Gaurav: Updating 'Cool_Sister' database...",
            "Gaurav: Patching 'Stubborn_But_Cute' file...",
            "Gaurav: Finalizing 'Awesome_Sister' credentials..."
        ]
        system_pool = [
            "System: Hardware check: 100% Awesome...",
            "System: Clearing 'Sadness.exe' from memory...",
            "System: Patching: 'Forever_Young_Module'...",
            "System: Generating 1,000,000% Happiness...",
            "System: Finalizing 'Favorite_Sibling' certificate...",
            "System: Analyzing 'Luck'... Found: 'Has 3 Great Brothers'...",
            "System: Initializing specialized patch for User: Riya...",
            "System: Calibrating Riya's Reflex_Engine for next TDM...",
            "System: Hardware check: Riya is 100% Certified Conqueror...",
            "System: Applying 'Anti-Lag' firmware to Riya's neural network...",
            "System: Optimizing Riya_Happiness_v2026.exe...",
            "System: Applying 'Stress-Free' firmware...",
            "System: Checking 'Party_Energy' levels...",
            "System: Verifying 'Best_Sister_Award' 2026...",
            "System: Initializing 'Cake_Eating' algorithm...",
            "System: Detecting 'Older_but_Wiser' status...",
            "System: Flushing 'Past_Worries' from RAM...",
            "System: Loading 'Good_Vibes_Only' library...",
            "System: Validating 'Heart_Health'... Status: Full of Love.",
            "System: System Reboot: Celebration in 3... 2... 1..."
        ]

        # 1. Multiple Conversation Sets (Gamer/Squad Vibe)
        convo_options = [
            # SET 1: The "Where is the Bot?" Vibe
            [
                "Piyush: @Gaurav @Kunal lobby me aao jaldi",
                "Kunal: Ruko bhai, Riya(BOT) ko update mil raha hai, varna fir se auto-recall mangegi. 😂",
                "Gaurav: @Riya Bot jaldi install kar, squad empty hai tera wait ho raha hai.",
                "Piyush: Waise Bot jo bhi ho, clutch toh Riya hi maarti hai end me. 👑",
                "System: Riya_Bot_v2026 deployed. See you in Erangel! 🪂😂"
            ],
            # SET 2: The "Pro-Player" Roast
            [
                "Gaurav: Check karo, Riya ka Aim-Bot enable ho gaya kya? 🎯",
                "Piyush: 😂 Aim-bot nahi, iska 'Luck-Factor' upgrade ho raha hai.",
                "Kunal: Sahi hai, bina scope ke headshot maarna iski purani aadat hai.(Ye Jhooth Hai...🙂)",
                "Gaurav: @Riya Ben, aaj aapka Birthday Hai!",
                "System: Optimization complete. MVP Status: Confirmed. 🔥(Jhooth Pe Jhooth...)"
            ],
            # SET 3: The "Conqueror" Vibe
            [
                "Kunal: System check: Riya's Aura is maxed out today. ✨",
                "Piyush: 1.0 AM and squad is still waiting for the MVP. Standard.",
                "Gaurav: @Riya Bot, jaldi aaja, aaj pura server tere naam kar denge! 🥂",
                "Kunal: Riya ready hai, ab bas drop pe panga lena baaki hai.",
                "System: Riya is a BOT certified by System ✔ 😂"
            ],
            #SET 4:
            [
                "Piyush: @Gaurav @Kunal kya gift lena hai is baar",
                "Kunal: Kya de Bhai....ab to ideas bhi khtm ho gye",
                "Gaurav: Lgta hai is baar Riya se hi Puchhna Padega...",
                "Piyush: Vo Nhi Bataegi...",
                "Kunal: koi Na aaj Shaam ko discuss krte hai..."
            ]
        ]

        # Randomly pick ONE conversation set for this session
        chat_script = random.choice(convo_options)

        selected_stages = [random.choice(piyush_pool), random.choice(kunal_pool), random.choice(gaurav_pool)]
        selected_stages.extend(random.sample(system_pool, 2))
        random.shuffle(selected_stages)

        sensors = [
            {"label": "PATIENCE", "val": random.randint(10, 30)},
            {"label": "SARCASM", "val": random.randint(85, 95)},
            {"label": "WISDOM", "val": random.randint(70, 85)},
            {"label": "LOVE", "val": 100}
        ]

        # 2. THE LOOP (Chat logic MUST be inside here)
        for i, stage in enumerate(selected_stages):
            percent = int((i + 1) * (100 / len(selected_stages)))
            
            # Update Logs
            log_status.markdown(f'<p class="android-text" style="text-align:left; font-size:0.8rem;">{stage}</p>', unsafe_allow_html=True)
            
            # Update Sensors (Fixed for clean UI)
            sensor_html = '<div style="background:#111; padding:10px; border:1px solid #333; border-radius:5px; font-family:monospace;">'
            for s in sensors:
                current_val = min(100, s['val'] + (random.randint(5, 10) * i)) 
                sensor_html += f"""
                <div style="margin-bottom:8px;">
                    <div style="display:flex; justify-content:space-between; color:#3ddc84; font-size:10px; margin-bottom:2px;">
                        <span>{s['label']}</span><span>{current_val}%</span>
                    </div>
                    <div style="background:#222; height:4px; width:100%; border-radius:2px;">
                        <div style="background:#3ddc84; height:4px; width:{current_val}%;"></div>
                    </div>
                </div>"""
            sensor_html += '</div>'
            # USE st.markdown with unsafe_allow_html=True instead of st.html
            sensor_box.markdown(sensor_html, unsafe_allow_html=True)

            # --- PREMIUM GAMER CHAT UI ---
            # This shows messages one by one as the progress bar moves
            current_chat = chat_script[:i+1] # Shows message 0, then 0-1, then 0-2...
            
            chat_html = '<div style="background:#0b141a; padding:15px; border-radius:15px; border: 1px solid #212d35; font-family: sans-serif;">'
            
            # We only show the last 3 messages to keep the "scrolling" feel
            for msg in current_chat[-3:]: 
                if ":" in msg:
                    name, text = msg.split(':', 1)
                    name_color = "#34d399" if "Piyush" in name else "#38bdf8" if "Kunal" in name else "#fbbf24"
                    if "System" in name: name_color = "#ff4b4b"
                    
                    msg_html = f'<div style="margin-bottom:12px; border-bottom: 1px solid #182229; padding-bottom:4px;">'
                    msg_html += f'<span style="color:{name_color}; font-size:0.7rem; font-weight:800; text-transform:uppercase; letter-spacing:0.8px;">{name}</span>'
                    msg_html += f'<p style="color:#e9edef; font-size:0.92rem; margin:3px 0 0 0; line-height:1.4;">{text}</p></div>'
                    chat_html += msg_html

            chat_html += '</div>'
            chat_box.markdown(chat_html, unsafe_allow_html=True)
            
            main_bar.progress(percent)
            time.sleep(2.5)

    

    # --- EVERYTHING BELOW THIS IS OUTSIDE THE LOOP ---
    main_placeholder.empty() 

    # 6. FINAL BIRTHDAY REVEAL
    st.markdown("<style>.stApp {background: linear-gradient(180deg, #FFDEE9 0%, #B5FFFC 100%) !important;}</style>", unsafe_allow_html=True)
    st.balloons()
    st.snow()
    st.markdown('<h1 class="birthday-title">SUCCESS!</h1>', unsafe_allow_html=True)
    st.markdown(f"""
        <div class="glass-card">
            <h2 style="color: #ad1457; margin-bottom:10px;">Happy Birthday, Riya! 🎂</h2>
            <div style="text-align: left; display: inline-block; color: #4A148C; font-size: 1.1rem;">
                <b>Software Version:</b> 2026.0 (Birthday Edition)<br>
                <b>Status:</b> Officially the Favorite Sibling<br>
                <b>New Features:</b> MVP Reflexes, Unlimited Cake Access
            </div>
        </div>
        """, unsafe_allow_html=True)

    try:
        # Note: Ensure giphy1.gif through giphy10.gif are in your folder!
        st.image(f"giphy{random.randint(1, 10)}.gif", width='stretch')
    except:
        st.write("🎉 (GIF Loading...)")
        
    st.markdown('<p style="color: #4A148C; text-align: center; font-weight: bold; margin-top: 20px;">Love from Piyush, Kunal, and Gaurav! ✨</p>', unsafe_allow_html=True)