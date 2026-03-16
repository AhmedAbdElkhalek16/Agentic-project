"""
Streamlit Web Interface for Story Teller
"""
import streamlit as st
from orchestrator import Orchestrator
from PIL import Image
import requests
from io import BytesIO


def main():
    """Main Streamlit application"""
    
    # Page config
    st.set_page_config(
        page_title="🎭 Story Teller AI",
        page_icon="📚",
        layout="wide"
    )
    
    # Title
    st.title("🎭 Story Teller AI")
    st.markdown("### Generate creative stories with AI-powered illustrations!")
    
    # Initialize orchestrator
    if 'orchestrator' not in st.session_state:
        st.session_state.orchestrator = Orchestrator()
    
    # Sidebar
    with st.sidebar:
        st.header("📖 About")
        st.markdown("""
        This app uses:
        - **Gemini Flash 2.5** for story writing
        - **Stable Diffusion XL** for image generation
        - **LangGraph** for workflow orchestration
        """)
        
        st.header("🎯 How to use")
        st.markdown("""
        1. Enter a story topic
        2. Click "Generate Story"
        3. Wait for the magic! ✨
        """)
    
    # Main content
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📝 Story Input")
        
        # Topic input
        topic = st.text_area(
            "Enter your story topic:",
            placeholder="Example: A brave knight fighting a dragon...",
            height=100
        )
        
        # Generate button
        if st.button("🚀 Generate Story", type="primary", width="stretch"):
            if topic.strip():
                with st.spinner("🎨 Creating your story..."):
                    result = st.session_state.orchestrator.generate_story(topic)
                    
                    if result["success"]:
                        st.session_state.result = result
                        st.success("✅ Story generated successfully!")
                    else:
                        st.error(f"❌ Error: {result['error']}")
            else:
                st.warning("⚠️ Please enter a topic first!")
    
    with col2:
        st.header("📖 Generated Content")
        
        # Display results
        if 'result' in st.session_state and st.session_state.result.get('success'):
            result = st.session_state.result
            
            # Story
            st.subheader("📚 Your Story")
            st.markdown(f"**Topic:** {result['topic']}")
            st.write(result['story'])
            
            # Image
            st.subheader("🎨 Illustration")
            if result.get('image_url'):
                try:
                    image_data = result['image_url']
                    
                    # Check if it's base64 data URI
                    if image_data.startswith('data:image'):
                        # Extract base64 part and decode
                        import base64
                        
                        base64_str = image_data.split(',')[1]
                        image_bytes = base64.b64decode(base64_str)
                        img = Image.open(BytesIO(image_bytes))
                        st.image(img, width="stretch")
                    else:
                        # It's a URL (fallback for other image sources)
                        response = requests.get(image_data)
                        img = Image.open(BytesIO(response.content))
                        st.image(img, width="stretch")
                        
                except Exception as e:
                    st.warning(f"⚠️ Could not display image: {str(e)}")
            else:
                st.info("ℹ️ No image was generated for this story")
                
            # Download button
            # Clean topic name for safe filename
            clean_topic = result['topic'].replace('\n', ' ').replace('\r', ' ')[:20]
            clean_topic = "".join(c for c in clean_topic if c.isalnum() or c in (' ', '-', '_')).strip()

            st.download_button(
                label="📥 Download Story",
                data=result['story'],
                file_name=f"story_{clean_topic if clean_topic else 'untitled'}.txt",
                mime="text/plain"
            )


if __name__ == "__main__":
    main()