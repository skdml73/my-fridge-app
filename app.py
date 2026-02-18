import streamlit as st
import requests
from bs4 import BeautifulSoup
import random
from youtube_search import YoutubeSearch

# 페이지 설정
st.set_page_config(page_title="오키나와 냉장고 셰프", page_icon="🍱")

# 제목
st.title("🍱 자취생을 위한 냉장고 파먹기")
st.write("냉장고에 있는 재료를 선택하면 요리를 추천해드려요!")

# 함수: 요리 검색
def get_recipes(query):
    url = f"https://www.10000recipe.com/recipe/list.html?q={query}&order=reco"
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        recipe_list = soup.select('.common_sp_list_li')
        results = []
        for item in recipe_list[:6]:
            try:
                title = item.select_one('.common_sp_caption_tit').text.strip()
                link = "https://www.10000recipe.com" + item.select_one('a.common_sp_link')['href']
                image = item.select_one('img')['src']
                results.append({'title': title, 'link': link, 'image': image})
            except:
                continue
        return results
    except:
        return []

# 함수: 유튜브 검색
def get_youtube_video(keyword):
    try:
        results = YoutubeSearch(keyword, max_results=1).to_dict()
        if results:
            return "https://www.youtube.com" + results[0]['url_suffix']
    except:
        return None
    return None

# 사이드바
with st.sidebar:
    st.header("재료 선택")
    tab_korea, tab_japan = st.tabs(["🇰🇷 한국식", "🇯🇵 일본식"])
    selected = []
    
    with tab_korea:
        if st.checkbox("김치"): selected.append("김치")
        if st.checkbox("스팸"): selected.append("스팸")
        if st.checkbox("두부"): selected.append("두부")
        if st.checkbox("참치"): selected.append("참치")
    with tab_japan:
        if st.checkbox("계란"): selected.append("계란")
        if st.checkbox("양파"): selected.append("양파")
        if st.checkbox("쯔유"): selected.append("쯔유")
        if st.checkbox("마요네즈"): selected.append("마요네즈")

    user_input = st.text_input("추가 재료 입력")
    if user_input: selected.append(user_input)
    
    btn = st.button("요리 찾기 🔍", type="primary")

# 메인 화면
if btn:
    if not selected:
        st.error("재료를 선택해주세요!")
    else:
        query = " ".join(selected)
        with st.spinner("레시피 검색 중..."):
            recipes = get_recipes(query)
        
        if not recipes:
            st.warning("레시피를 찾지 못했어요.")
        else:
            # 랜덤 추천
            st.divider()
            st.subheader("🎲 오늘의 추천 메뉴")
            lucky = random.choice(recipes)
            st.info(f"추천: **{lucky['title']}**")
            
            # 유튜브 영상 로딩
            with st.spinner("영상 가져오는 중..."):
                vid = get_youtube_video(lucky['title'])
            
            if vid:
                st.video(vid)
            else:
                st.image(lucky['image'])
                
            st.markdown(f"[👉 레시피 보러가기]({lucky['link']})")
            st.divider()
            
            # 목록 출력
            st.write("📋 검색 결과")
            cols = st.columns(2)
            for i, r in enumerate(recipes):
                with cols[i % 2]:
                    st.image(r['image'])
                    st.caption(r['title'])
                    st.markdown(f"[레시피 보기]({r['link']})")