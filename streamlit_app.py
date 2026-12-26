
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
    st.title("DİSİS")
    st.subheader("Dijital Sözcük İzleme ve Sınıflandırma Sistemi")

    st.write(
        "Türkçedeki sözcüklerin dijital ortamdaki "
        "anlam değişimlerini ve günlük dile taşınma "
        "göstergelerini inceleyen araştırma platformu."
    )

    st.divider()

    st.header("Sözcüklerin dijital yolculuğu")

    a, b, c = st.columns(3)
    a.metric("Aday sözcük", "8")
    b.metric("Araştırma verisi", "Henüz girilmedi")
    c.metric("Anket yanıtı", "Henüz girilmedi")

    st.info(
        "Bu sürüm başlangıç prototipidir. "
        "Gösterilen 8 sözcük araştırma adayıdır; "
        "henüz doğrulanmış sonuç değildir."
    )

    st.subheader("Araştırmanın amacı")
    st.write(
        "Dijital platformlarda farklı anlamlarda kullanılan "
        "Türkçe sözcüklerin kullanım biçimlerini, "
        "yaygınlaşma göstergelerini ve günlük dildeki "
        "karşılıklarını incelemek."
    )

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
