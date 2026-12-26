
import streamlit as st

st.set_page_config(
    page_title="DİSİS | Dijital Sözcük İzleme Sistemi",
    page_icon="📚",
    layout="wide"
)
st.sidebar.image("WhatsApp Image 2026-12-26 at 23.11.54.jpeg", width=190)
st.markdown("""
<style>
.stApp {
    background-color: #F4F1EA;
}
h1, h2, h3 {
    color: #17263C;
}
[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E8E6F0;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("📚 DİSİS")
st.sidebar.caption("Dijital Sözcük İzleme ve Sınıflandırma Sistemi")

sayfa = st.sidebar.radio(
    "MENÜ",
    [
        "Ana Sayfa",
        "Sözcük Kütüphanesi",
        "Veri Merkezi",
        "Analiz Paneli"
    ]
)

kelimeler = {
    "Sarmak": "Bir şeyi çok beğenmek, ilgi duymak.",
    "Düşmek": "Bir kişiye veya içeriğe yoğun ilgi duymak.",
    "Yürümek": "Birine romantik veya flörtöz biçimde yaklaşmak.",
    "Yakmak": "Bağlama göre güçlü duygusal tepki veya hayranlık ifade etmek.",
    "Gömmek": "Birini veya bir şeyi sert biçimde eleştirmek.",
    "Akmak": "Bir ortamda vakit geçirmek, eğlenmek.",
    "Patlamak": "Bağlama göre viral olmak veya çok gülmek.",
    "Çöküş": "Bir kişinin itibar veya popülerlik kaybı."
}

if sayfa == "Ana Sayfa":

    st.markdown("""
    <style>
    .disis-hero {
        background: linear-gradient(120deg, #17263C, #263D59);
        padding: 42px 38px;
        border-radius: 18px;
        color: #F8F5EE;
        margin-bottom: 28px;
        border-bottom: 4px solid #B99A61;
    }
    .disis-hero h1 {
        color: #F8F5EE;
        font-size: 38px;
        margin-bottom: 8px;
        letter-spacing: 2px;
    }
    .disis-hero p {
        color: #E8E1D4;
        font-size: 17px;
        line-height: 1.7;
    }
    .disis-card {
        background: #FFFFFF;
        border: 1px solid #E5DED1;
        border-radius: 14px;
        padding: 22px;
        min-height: 145px;
    }
    .disis-card h3 {
        color: #17263C;
        font-size: 18px;
        margin-bottom: 10px;
    }
    .disis-card p {
        color: #5D6875;
        font-size: 14px;
        line-height: 1.6;
    }
    .disis-section {
        background: #FFFFFF;
        border-left: 4px solid #B99A61;
        padding: 22px 25px;
        border-radius: 10px;
        margin-top: 28px;
        margin-bottom: 20px;
    }
    .disis-section h3 {
        color: #17263C;
    }
    .disis-section p {
        color: #4E5967;
        line-height: 1.8;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="disis-hero">
        <h1>DİSİS</h1>
        <p>
        Dijital Sözcük İzleme ve Sınıflandırma Sistemi
        </p>
        <p>
        Kelimelerin dijital dünyadaki dönüşümünü,
        anlam yolculuğunu ve gündelik dile yansımalarını
        bilimsel verilerle inceleyin.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Sözcüklerin Dijital Yolculuğu")
    st.write("Dil, dijital dünyada değişir; sözcükler yeni anlamlar ve kullanım biçimleri kazanır.")

    a, b, c = st.columns(3)

    a.metric("Aday Sözcük", len(kelimeler))
    b.metric("Araştırma Verisi", "Henüz girilmedi")
    c.metric("Anket Yanıtı", "Henüz girilmedi")

    st.markdown("""
    <div class="disis-section">
        <h3>Araştırmanın Amacı</h3>
        <p>
        Dijital platformlarda farklı anlamlarda kullanılan Türkçe
        sözcüklerin kullanım biçimlerini, yaygınlaşma göstergelerini
        ve günlük dildeki karşılıklarını incelemek.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Araştırma Modülleri")

    x, y, z = st.columns(3)

    with x:
        st.markdown("""
        <div class="disis-card">
            <h3>01 · Sözcük Kütüphanesi</h3>
            <p>Sözcüklerin geleneksel ve dijital anlamlarını inceleyin.</p>
        </div>
        """, unsafe_allow_html=True)

    with y:
        st.markdown("""
        <div class="disis-card">
            <h3>02 · Veri Merkezi</h3>
            <p>Dijital örnekleri ve araştırma verilerini düzenleyin.</p>
        </div>
        """, unsafe_allow_html=True)

    with z:
        st.markdown("""
        <div class="disis-card">
            <h3>03 · Analiz Paneli</h3>
            <p>Kullanım ve yaygınlaşma göstergelerini değerlendirin.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; padding:25px 0 8px 0; color:#7B817F;">
        <i>Kelimeyi Anla, Çağı Yorumla.</i>
    </div>
    """, unsafe_allow_html=True)
elif sayfa == "Sözcük Kütüphanesi":
    st.title("Sözcük Kütüphanesi")

    secim = st.selectbox(
        "İncelemek istediğiniz sözcüğü seçin",
        list(kelimeler.keys())
    )

    st.subheader(secim)
    st.write("Aday dijital kullanım:")
    st.info(kelimeler[secim])

    st.caption(
        "Bu açıklamalar araştırma adaylarıdır. "
        "Kaynak ve bağlam incelemesiyle doğrulanmalıdır."
    )

    st.divider()
    st.subheader("Yeni sözcük kaydı")

    yeni = st.text_input("Sözcük")
    anlam = st.text_area("Dijital kullanım ve anlamı")

    if st.button("Sözcüğü kaydet"):
        if yeni.strip() and anlam.strip():
            st.success(
                "Giriş alındı. Kalıcı kayıt özelliği "
                "bir sonraki geliştirme aşamasında eklenecek."
            )
        else:
            st.warning("İki alanı da doldurun.")

elif sayfa == "Veri Merkezi":
    st.title("Dijital Veri Merkezi")

    st.write(
        "Sosyal medya örnekleri ve anket verileri "
        "bu bölümde incelenecektir."
    )

    st.info(
        "Veri yükleme ve kalıcı kayıt sistemi "
        "bir sonraki aşamada kurulacaktır. "
        "Henüz araştırma verisi girilmemiştir."
    )

elif sayfa == "Analiz Paneli":
    st.title("Yaygınlaşma ve Analiz Paneli")

    st.write(
        "Sözcüklerin farklı platformlarda, tarihlerde "
        "ve günlük konuşmada kullanım göstergeleri "
        "burada değerlendirilecektir."
    )

    st.info(
        "Gerçek veriler girildikten sonra "
        "karşılaştırmalı grafikler ve puanlama "
        "sistemi etkinleştirilecektir."
    )

st.divider()
st.caption(
    "DİSİS | Öğrenci Araştırma Projesi | İlk Prototip"
)
