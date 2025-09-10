import streamlit as st
import cv2
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from io import BytesIO
from streamlit_image_comparison import image_comparison
import os

# =========================
# إعداد الصفحة
# =========================
st.set_page_config(
    page_title="Image Processing Learning App",
    layout="wide",
    page_icon="📸"
)

# =========================
# بنر علوي (الصورة الرئيسية)
# =========================
image_path = r"banner.png.png"

if os.path.exists(image_path):
    st.image(
        image_path,
        caption="Image Processing Banner",
        use_container_width=True
    )
else:
    st.error(f"❌ الصورة غير موجودة في المسار: {image_path}")

# =========================
# العنوان الرئيسي
# =========================
st.markdown(
    """

    <h3 style="text-align:center; color:#34495E; font-weight:normal; margin-bottom:30px;">
        تعلم أساسيات معالجة الصور خطوة بخطوة مع أمثلة عملية ✅
    </h3>
    """,
    unsafe_allow_html=True
)




# =========================
# وصف الموقع بشكل تفاعلي وجذاب
# =========================
st.markdown(
    """
    <div 
        <h2 style="color:#FFFFFF; margin-bottom:15px;">عن تطبيقنا التعليمي لمعالجة الصور</h2>
        <p style="color:#FFFFFF; font-size:18px; line-height:1.6; margin-bottom:20px;">
            🚀 استكشف عالم معالجة الصور الرقمية بطريقة عملية وتفاعلية!  
            تعلم تعديل الصور، تحسين جودتها، اكتشاف الحواف، تطبيق الفلاتر، تنفيذ العمليات المورفولوجية، التجزئة، وضغط الصور بسهولة.
        </p>
        <div style="display:flex; justify-content:space-around; flex-wrap:wrap; margin-top:20px;">
            <div style="width:150px; margin:10px;">
                <img src='https://img.icons8.com/color/96/000000/picture.png'/>
                <p style="font-weight:bold; color:#FFFFFF;">أساسيات الصور</p>
            </div>
            <div style="width:150px; margin:10px;">
                <img src='https://img.icons8.com/color/96/000000/histogram.png'/>
                <p style="font-weight:bold; color:#FFFFFF;">الهستوجرام</p>
            </div>
            <div style="width:150px; margin:10px;">
                <img src='https://img.icons8.com/color/96/000000/filter.png'/>
                <p style="font-weight:bold; color:#FFFFFF;">الفلاتر</p>
            </div>
            <div style="width:150px; margin:10px;">
                <img src='https://img.icons8.com/color/96/000000/edges.png'/>
                <p style="font-weight:bold; color:#FFFFFF;">اكتشاف الحواف</p>
            </div>
            <div style="width:150px; margin:10px;">
                <img src='https://img.icons8.com/color/96/000000/morph.png'/>
                <p style="font-weight:bold; color:#FFFFFF;">عمليات مورفولوجية</p>
            </div>
            <div style="width:150px; margin:10px;">
                <img src='https://img.icons8.com/color/96/000000/crop.png'/>
                <p style="font-weight:bold; color:#FFFFFF;">تجزئة الصور</p>
            </div>
            <div style="width:150px; margin:10px;">
                <img src='https://img.icons8.com/color/96/000000/compression.png'/>
                <p style="font-weight:bold; color:ر;">ضغط الصور</p>
            </div>
        </div>
        <p style="color:#16A085; font-weight:bold; font-size:18px; margin-top:25px;">
            ✅ كل موضوع يأتي مع أمثلة عملية لتطبيق ما تعلمته مباشرة على صور حقيقية!
        </p>
    </div>
    """,
    unsafe_allow_html=True
)



# =========================
# من نحن وماذا نقدم للطلاب كأعمدة جانبية
# =========================
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 👩‍🏫 من نحن
    - نحن فريق تعليمي يهتم بتقديم محتوى عملي وتفاعلي لتعلم معالجة الصور الرقمية بطريقة سهلة وشيقة.
    - هدفنا تحويل المفاهيم النظرية إلى تجارب عملية ملموسة لتسهيل التعلم.
    - دعم الطلاب لتطبيق كل درس بشكل عملي على صور حقيقية.
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    ### 🎓 ماذا نقدم للطلاب
    - محتوى تفاعلي وسهل الفهم مع أمثلة عملية.
    - تجربة عملية مباشرة على الصور.
    - تعلم أساسيات الصور، الفلاتر، الهستوجرام، اكتشاف الحواف، العمليات المورفولوجية، التجزئة وضغط الصور.
    - إمكانية تحميل الصور والنتائج لمراجعتها لاحقًا.
    """, unsafe_allow_html=True)









# =========================
# محتوى الصفحة: ماذا ستتعلم ومميزات التطبيق
# =========================
col1, col2 = st.columns(2)

with col1:
    st.markdown(
        """
        ### 🎯 ماذا ستتعلم؟
        - أساسيات الصور الرقمية
        - الهستوجرام وتحسين الصور
        - الفلاتر المختلفة
        - اكتشاف الحواف
        - العمليات المورفولوجية
        - التجزئة (Segmentation)
        - ضغط الصور
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        ### 🚀 مميزات التطبيق
        - محتوى تفاعلي وسهل الفهم
        - تجربة عملية مباشرة على الصور
        - واجهة بسيطة وعصرية
        - إمكانية تحميل نتائجك
        """,
        unsafe_allow_html=True
    )

# =========================
# خط فاصل أنيق
# =========================
st.markdown("<hr style='margin:30px 0; border: 1px solid #ddd;'>", unsafe_allow_html=True)

# =========================
# قائمة المواضيع
# =========================
menu = [
    "Image Basics",
    "Histogram & Equalization",
    "Filtering",
    "Edge Detection",
    "Morphological Operations",
    "Segmentation",
    "Image Compression"
]
choice = st.sidebar.selectbox("📂 اختر موضوع للتعلم", menu)

# =========================
# 1️⃣ Image Basics
# =========================
if choice == "Image Basics":
    st.header("📌 Image Basics")
    with st.expander("📖 تعلم المزيد عن هذا القسم"):
        st.write("""
        الصورة هي مصفوفة من البكسلات. هناك نوعان رئيسيان:  
        - RGB Image: كل بكسل يحتوي على ثلاث قيم (أحمر، أخضر، أزرق)  
        - Grayscale Image: كل بكسل يحتوي على قيمة واحدة فقط من 0-255  
        يمكن فصل القنوات لمعرفة توزيع الألوان والتحكم بها.
        """)

    # خيار رفع الصورة دائمًا
    uploaded_file = st.file_uploader("📤 ارفع صورة:", type=["jpg", "png", "jpeg"])
    
    if uploaded_file is not None:
        img = np.array(Image.open(uploaded_file))

        # التأكد من أن الصورة ثلاثية القنوات
        if len(img.shape) == 2:  # صورة رمادية
            img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        elif img.shape[2] == 4:  # صورة بها قناة ألفا
            img_color = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        else:
            img_color = img.copy()

        # تحويل للصورة الرمادية
        gray = cv2.cvtColor(img_color, cv2.COLOR_RGB2GRAY)
        
        # عرض الصورة الأصلية والصورة الرمادية
        col1, col2 = st.columns(2)
        with col1:
            st.image(img_color, caption="الصورة الأصلية", use_column_width=True)
        with col2:
            st.image(gray, caption="Grayscale", use_column_width=True, channels="GRAY")

        # فصل القنوات (اختياري)
        #B, G, R = cv2.split(img_color)
        #st.image(R, caption="القناة الحمراء (Red)", use_column_width=True, channels="GRAY")
        #st.image(G, caption="القناة الخضراء (Green)", use_column_width=True, channels="GRAY")
        #st.image(B, caption="القناة الزرقاء (Blue)", use_column_width=True, channels="GRAY")

        # زر تحميل الصورة الرمادية
        im_pil = Image.fromarray(gray)
        buf = BytesIO()
        im_pil.save(buf, format="PNG")
        st.download_button(
            label="⬇️ تحميل Grayscale",
            data=buf.getvalue(),
            file_name="grayscale.png",
            mime="image/png"
        )

# =========================
# 2️⃣ Histogram & Equalization
# =========================
elif choice == "Histogram & Equalization":
    st.set_page_config(
        page_title="📌 Histogram & Equalization",
        layout="wide",
        page_icon="📸"
    )

    # =========================
    # العنوان الفرعي للقسم
    # =========================
    st.markdown(
        "<h1 style='text-align:center; color:#2C3E50;'>📌 Histogram & Equalization</h1>",
        unsafe_allow_html=True
    )

    # =========================
    # الشرح العام للقسم
    # =========================
    st.write("""
📌 **مقدمة عامة عن Histogram & Equalization**  
الهيستوجرام هو تمثيل بياني لتوزيع قيم البكسلات في الصورة.  
يساعدنا على معرفة ما إذا كانت الصورة مظلمة، فاتحة جدًا، أو متباينة جيدًا.  

**Histogram Equalization**: تهدف لإعادة توزيع قيم البكسلات بحيث تملأ المجال من 0 إلى 255، مما يزيد التباين ويظهر تفاصيل لم تكن واضحة.  

**أنواع التسوية الشائعة**:  
- Global Histogram Equalization: إعادة توزيع قيم البكسلات على كامل الصورة.  
- CLAHE (Adaptive Equalization): تحسين التباين محليًا لكل جزء من الصورة لتجنب الإفراط في التسوية.  
- Channel Equalization: تطبيق التسوية على القنوات اللونية بشكل منفصل للحفاظ على الألوان الطبيعية.
""")

    # =========================
    # Global Equalization
    # =========================
    with st.expander("🔹 Global Histogram Equalization (Grayscale)"):
        st.write("""
**شرح Global Histogram Equalization:**  
- إعادة توزيع القيم الرمادية على كامل مجال 0-255.  
- يزيد التباين في الصور الغامقة أو المظلمة.  
- يستخدم غالبًا في الصور الطبية والأقمار الصناعية.
        """)

        uploaded_file_eq = st.file_uploader("📤 ارفع صورة لتطبيق Equalization:", type=["jpg", "png", "jpeg"], key="eq")

        if uploaded_file_eq is not None:
            img = np.array(Image.open(uploaded_file_eq))

            # التأكد من أن الصورة ثلاثية القنوات
            if len(img.shape) == 2:  
                img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
            elif img.shape[2] == 4:
                img_color = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            else:
                img_color = img.copy()

            gray = cv2.cvtColor(img_color, cv2.COLOR_RGB2GRAY)
            eq_gray = cv2.equalizeHist(gray)

            st.image(eq_gray, caption="Global Equalized", use_column_width=True, channels="GRAY")
            image_comparison(img1=gray, img2=eq_gray, label1="Original", label2="Global Equalized")

            im_pil = Image.fromarray(eq_gray)
            buf = BytesIO()
            im_pil.save(buf, format="PNG")
            st.download_button("⬇️ تحميل Global Equalized", data=buf.getvalue(), file_name="global_equalized.png", mime="image/png")
        else:
            st.info("📌 ارفع صورة لتطبيق Global Histogram Equalization")

    # =========================
    # CLAHE
    # =========================
    with st.expander("🔹 CLAHE (Adaptive Histogram Equalization)"):
        st.write("""
**شرح CLAHE (Contrast Limited Adaptive Histogram Equalization):**  
- تقسم الصورة إلى مربعات صغيرة (Tiles).  
- لكل مربع يتم تطبيق التسوية على حدة.  
- يمنع الإفراط في تحسين التباين عن طريق Clip Limit.  
- مثالي للصور التي تحتوي على اختلافات كبيرة في الإضاءة.
        """)
        uploaded_file_clahe = st.file_uploader("📤 ارفع صورة لتطبيق CLAHE:", type=["jpg", "png", "jpeg"], key="clahe")

        if uploaded_file_clahe is not None:
            img = np.array(Image.open(uploaded_file_clahe))

            if len(img.shape) == 2:  
                img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
            elif img.shape[2] == 4:
                img_color = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            else:
                img_color = img.copy()

            gray = cv2.cvtColor(img_color, cv2.COLOR_RGB2GRAY)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
            eq_clahe = clahe.apply(gray)

            st.image(eq_clahe, caption="CLAHE Equalized", use_column_width=True, channels="GRAY")
            image_comparison(img1=gray, img2=eq_clahe, label1="Original", label2="CLAHE Equalized")

            im_pil = Image.fromarray(eq_clahe)
            buf = BytesIO()
            im_pil.save(buf, format="PNG")
            st.download_button("⬇️ تحميل CLAHE Equalized", data=buf.getvalue(), file_name="clahe_equalized.png", mime="image/png")
        else:
            st.info("📌 ارفع صورة لتطبيق CLAHE Equalization")

    # =========================
    # Channel Equalization
    # =========================
    with st.expander("🔹 Equalization لكل قناة لونية (R/G/B)"):
        st.write("""
**شرح Channel Equalization:**  
- تطبيق التسوية على القنوات اللونية (R/G/B) أو قناة Y في YCrCb.  
- يحافظ على ألوان الصورة الطبيعية مع تحسين التباين.  
- مناسب للصور الملونة التي تحتاج لتحسين التباين دون تشويه الألوان.
        """)
        uploaded_file_ch = st.file_uploader("📤 ارفع صورة لتطبيق Channel Equalization:", type=["jpg", "png", "jpeg"], key="channel_eq")

        if uploaded_file_ch is not None:
            img = np.array(Image.open(uploaded_file_ch))

            if len(img.shape) == 2:  
                img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
            elif img.shape[2] == 4:
                img_color = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            else:
                img_color = img.copy()

            if len(img_color.shape) == 3:
                img_y_cr_cb = cv2.cvtColor(img_color, cv2.COLOR_RGB2YCrCb)
                img_y_cr_cb[:,:,0] = cv2.equalizeHist(img_y_cr_cb[:,:,0])
                eq_color = cv2.cvtColor(img_y_cr_cb, cv2.COLOR_YCrCb2RGB)

                st.image(eq_color, caption="Channel Equalized", use_column_width=True)
                image_comparison(img1=img_color, img2=eq_color, label1="Original", label2="Channel Equalized")

                im_pil = Image.fromarray(eq_color)
                buf = BytesIO()
                im_pil.save(buf, format="PNG")
                st.download_button("⬇️ تحميل Channel Equalized", data=buf.getvalue(), file_name="channel_equalized.png", mime="image/png")
        else:
            st.info("📌 ارفع صورة لتطبيق Channel Equalization")


# =========================
# 3️⃣ Filtering
# =========================
elif choice == "Filtering":
    
    st.header("📌 Filtering")
    with st.expander("📖 تعلم المزيد عن هذا القسم"):
        st.write("""
📌 الفصل الثاني: Filtering (إزالة الضوضاء)
🔹 Gaussian Filter: تمويه ناعم يقلل الضوضاء
🔹 Median Filter: يحافظ على الحواف ويزيل النقاط العشوائية
🔹 Laplacian Filter: لتقوية الحواف
🔹 Bilateral Filter: يقلل الضوضاء مع الحفاظ على الحواف
🔹 Sharpening Filter: لتوضيح التفاصيل
🔹 Emboss Filter: تأثير نقش
🔹 Edge Enhancing: تقوية الحواف بشكل خفيف
""")

    # اختيار الفلتر من القائمة
    selected_filter = st.selectbox("اختر الفلتر الذي تريد التعلم عنه:", 
                                   ["Gaussian", "Median", "Laplacian", "Bilateral", "Sharpen", "Emboss", "Edge Enhancing"])

    # عرض شرح لكل فلتر
    filter_desc = {
        "Gaussian": "فلتر Gaussian يقوم بتمويه الصورة لتقليل الضوضاء مع الحفاظ على التفاصيل بشكل نسبي. مناسب للصور الغامقة أو المشوشة.",
        "Median": "فلتر Median يحافظ على الحواف ويزيل النقاط البيضاء والسوداء العشوائية. مثالي لضوضاء Salt & Pepper.",
        "Laplacian": "فلتر Laplacian يقوم بتقوية الحواف عن طريق حساب التغيرات في مستويات الرمادي.",
        "Bilateral": "فلتر Bilateral يقلل الضوضاء مع الحفاظ على الحواف. يستخدم Gaussian Space وColor.",
        "Sharpen": "فلتر Sharpen يزيد وضوح التفاصيل عن طريق تعزيز الحواف.",
        "Emboss": "فلتر Emboss يعطي تأثير نقش للصورة، حيث تظهر الحواف بارزة وكأنها مطبوعة.",
        "Edge Enhancing": "فلتر Edge Enhancing (Unsharp Mask) يقوم بتقوية الحواف بشكل خفيف لزيادة وضوح الصورة."
    }

    st.subheader(f"📖 شرح {selected_filter} Filter")
    st.write(filter_desc[selected_filter])

    # رفع الصورة للفيلتر
    uploaded_file_filter = st.file_uploader(f"📤 ارفع صورة لتطبيق {selected_filter} Filter:", type=["jpg", "png", "jpeg"])
    
    # --- بداية الشرط المهم ---
    if uploaded_file_filter is not None:
        filter_img = np.array(Image.open(uploaded_file_filter))
        
        # التأكد من أن نوع البيانات هو uint8
        if filter_img.dtype != np.uint8:
            filter_img = np.clip(filter_img, 0, 255).astype(np.uint8)

        # Gaussian & Median & Edge Enhancing تحتاج الكيرنل
        if selected_filter in ["Gaussian", "Median", "Edge Enhancing"]:
            k = st.slider("اختر حجم الكيرنل (Kernel Size):", 1, 15, 3, step=2)
            if k % 2 == 0:
                k += 1

        # ================= Gaussian =================
        if selected_filter == "Gaussian":
            result = cv2.GaussianBlur(filter_img, (k, k), 0)

        # ================= Median =================
        elif selected_filter == "Median":
            result = cv2.medianBlur(filter_img, k)

        # ================= Laplacian =================
        elif selected_filter == "Laplacian":
            gray = cv2.cvtColor(filter_img, cv2.COLOR_RGB2GRAY)
            result = cv2.Laplacian(gray, cv2.CV_64F)
            result = cv2.convertScaleAbs(result)

        # ================= Bilateral =================
        elif selected_filter == "Bilateral":
            # التأكد من أن الصورة 3 قنوات
            if filter_img.ndim == 3 and filter_img.shape[-1] == 4:  # BGRA → BGR
               filter_img = cv2.cvtColor(filter_img, cv2.COLOR_BGRA2BGR) # تم تصحيح الخطأ هنا أيضًا
            
            result = cv2.bilateralFilter(filter_img, d=9, sigmaColor=75, sigmaSpace=75)

        # ================= Sharpen =================
        elif selected_filter == "Sharpen":
            kernel_sharpening = np.array([[0,-1,0], [-1,5,-1], [0,-1,0]])
            result = cv2.filter2D(filter_img, -1, kernel_sharpening)

        # ================= Emboss =================
        elif selected_filter == "Emboss":
            kernel_emboss = np.array([[-2,-1,0],[-1,1,1],[0,1,2]])
            result = cv2.filter2D(filter_img, -1, kernel_emboss) + 128

        # ================= Edge Enhancing =================
        elif selected_filter == "Edge Enhancing":
            gaussian = cv2.GaussianBlur(filter_img, (k, k), 0)
            result = cv2.addWeighted(filter_img, 1.5, gaussian, -0.5, 0)

        # --- الكود التالي الآن موجود داخل الشرط وهو المكان الصحيح ---
        
        # عرض المقارنة
        st.subheader(f"🔹 مقارنة Original / {selected_filter}")
        image_comparison(img1=filter_img, img2=result, label1="Original", label2=selected_filter)

        # زر تحميل
        # التأكد من أن النتيجة من النوع الصحيح قبل تحويلها
        if result.dtype != np.uint8:
            result = np.clip(result, 0, 255).astype(np.uint8)
            
        im_pil = Image.fromarray(result)
        buf = BytesIO()
        im_pil.save(buf, format="PNG")
        st.download_button(
            label=f"⬇️ تحميل الصورة بعد تطبيق {selected_filter} Filter",
            data=buf.getvalue(),
            file_name=f"{selected_filter.lower()}_filter.png",
            mime="image/png"
        )
    # --- نهاية الشرط المهم ---


# =========================
# 4️⃣ Edge Detection
# =========================
elif choice == "Edge Detection":
    st.header("📌 Edge Detection")

    # عرض الشرح العام والفلاتر دائمًا
    st.write("""
📌 **مقدمة عامة عن Edge Detection**  
اكتشاف الحواف يحدد حدود الأجسام في الصورة.  
يستخدم في التطبيقات مثل التعرف على الوجوه، الروبوتات، والرؤية الحاسوبية.
""")

    # اختيار نوع الفلتر
    selected_filter = st.selectbox("اختر الفلتر الذي تريد التعلم عنه:", 
                                   ["Sobel", "Canny", "Laplacian", "Prewitt", "Scharr"])

    # شروحات الفلاتر
    filter_desc = {
        "Sobel": "فلتر Sobel يكتشف الحواف بالاعتماد على التغيرات الأفقية والرأسية. يمكن تعديل حجم الكيرنل لتحديد حساسية الكشف.",
        "Canny": "فلتر Canny يكتشف الحواف بشكل متقدم باستخدام Gaussian، Gradient، Non-Maximum Suppression، و Double Threshold.",
        "Laplacian": "فلتر Laplacian يعتمد على التفاضل الثاني لاكتشاف الحواف. حساس لتغيرات الإضاءة الصغيرة.",
        "Prewitt": "فلتر Prewitt مشابه لـ Sobel لاكتشاف الحواف باستخدام مجموع التغيرات الأفقية والرأسية.",
        "Scharr": "فلتر Scharr نسخة محسنة من Sobel لدقة أعلى في اكتشاف الحواف."
    }

    st.subheader(f"📖 شرح {selected_filter} Filter")
    st.write(filter_desc[selected_filter])

    # رفع صورة واحدة فقط لجميع الفلاتر
    if 'edge_image' not in st.session_state:
        uploaded_file_edge = st.file_uploader(f"📤 ارفع صورة لتطبيق {selected_filter} Filter:", type=["jpg", "png", "jpeg"])
        if uploaded_file_edge is not None:
            img_edge = np.array(Image.open(uploaded_file_edge))
            if len(img_edge.shape) == 2:
                st.session_state.edge_image = cv2.cvtColor(img_edge, cv2.COLOR_GRAY2RGB)
            elif img_edge.shape[2] == 4:
                st.session_state.edge_image = cv2.cvtColor(img_edge, cv2.COLOR_BGRA2BGR)
            else:
                st.session_state.edge_image = img_edge.copy()
    else:
        img_edge = st.session_state.edge_image

    # إذا تم رفع الصورة، يتم تطبيق الفلاتر
    if 'edge_image' in st.session_state:
        gray = cv2.cvtColor(img_edge, cv2.COLOR_RGB2GRAY)

        # عناصر التحكم حسب الفلتر فوق الصورة
        if selected_filter in ["Sobel", "Prewitt", "Scharr"]:
            k = st.slider("اختر حجم الكيرنل (Kernel Size):", 1, 31, 3, step=2)
            if k % 2 == 0:
                k += 1
        elif selected_filter == "Canny":
            th1 = st.slider("Threshold1", 0, 255, 100)
            th2 = st.slider("Threshold2", 0, 255, 150)

        # تطبيق الفلاتر على الصورة المشتركة
        if selected_filter == "Sobel":
            sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=k)
            sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=k)
            result = cv2.magnitude(sobelx, sobely)

        elif selected_filter == "Canny":
            result = cv2.Canny(gray, th1, th2)

        elif selected_filter == "Laplacian":
            laplacian = cv2.Laplacian(gray, cv2.CV_64F)
            result = cv2.convertScaleAbs(laplacian)

        elif selected_filter == "Prewitt":
            kernelx = np.array([[1,0,-1],[1,0,-1],[1,0,-1]])
            kernely = np.array([[1,1,1],[0,0,0],[-1,-1,-1]])
            prewittx = cv2.filter2D(gray, -1, kernelx)
            prewitty = cv2.filter2D(gray, -1, kernely)
            result = cv2.magnitude(prewittx.astype(np.float32), prewitty.astype(np.float32))

        elif selected_filter == "Scharr":
            scharrx = cv2.Scharr(gray, cv2.CV_64F, 1, 0)
            scharry = cv2.Scharr(gray, cv2.CV_64F, 0, 1)
            result = cv2.magnitude(scharrx, scharry)

        # عرض مقارنة قبل/بعد
        st.subheader(f"🔹 مقارنة Original / {selected_filter}")
        image_comparison(img1=gray, img2=result, label1="Original Gray", label2=selected_filter)

        # زر تحميل النتيجة
        im_pil = Image.fromarray(np.uint8(result))
        buf = BytesIO()
        im_pil.save(buf, format="PNG")
        st.download_button(
            label=f"⬇️ تحميل نتيجة {selected_filter} Filter",
            data=buf.getvalue(),
            file_name=f"{selected_filter.lower()}_edge.png",
            mime="image/png"
        )
# =========================
# 5️⃣ Morphological Operations
# =========================
elif choice == "Morphological Operations":
    st.header("📌 Morphological Operations")

    # عرض الشرح العام دائمًا
    st.write("""
📌 **مقدمة عامة عن Morphological Operations**  
تعمل عادة على الصور الثنائية لتعديل شكل البكسلات والأجسام.  
- **Erosion**: يزيل البكسلات من حدود الأجسام (إزالة الضوضاء).  
- **Dilation**: يضيف بكسلات حول الأجسام (سد الفجوات).  
- **Opening**: Erosion ثم Dilation لإزالة الضوضاء الصغيرة.  
- **Closing**: Dilation ثم Erosion لسد الفجوات الصغيرة.
    """)

    # اختيار العملية
    selected_operation = st.selectbox("اختر العملية المراد التعلم عنها:", 
                                      ["Erosion", "Dilation", "Opening", "Closing"])

    # شروحات العمليات
    operation_desc = {
        "Erosion": "💡 Erosion يزيل البكسلات من حدود الأجسام، مفيد لإزالة النقاط البيضاء الصغيرة.",
        "Dilation": "💡 Dilation يضيف بكسلات حول الأجسام، يستخدم لسد الفجوات الصغيرة.",
        "Opening": "💡 Opening = Erosion ثم Dilation، يزيل الضوضاء الصغيرة مع الحفاظ على شكل الجسم.",
        "Closing": "💡 Closing = Dilation ثم Erosion، يسد الفجوات الصغيرة داخل الأجسام."
    }

    st.subheader(f"📖 شرح {selected_operation}")
    st.write(operation_desc[selected_operation])

    # رفع صورة واحدة لجميع العمليات
    if 'morph_image' not in st.session_state:
        uploaded_file_morph = st.file_uploader(f"📤 ارفع صورة لتطبيق {selected_operation}:", type=["jpg", "png", "jpeg"])
        if uploaded_file_morph is not None:
            img_morph = np.array(Image.open(uploaded_file_morph))
            if len(img_morph.shape) == 2:
                st.session_state.morph_image = cv2.cvtColor(img_morph, cv2.COLOR_GRAY2RGB)
            elif img_morph.shape[2] == 4:
                st.session_state.morph_image = cv2.cvtColor(img_morph, cv2.COLOR_BGRA2BGR)
            else:
                st.session_state.morph_image = img_morph.copy()
    else:
        img_morph = st.session_state.morph_image

    # إذا تم رفع الصورة، يمكن تطبيق العملية
    if 'morph_image' in st.session_state:
        gray = cv2.cvtColor(img_morph, cv2.COLOR_RGB2GRAY)
        _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

        # التحكم في حجم الكيرنل فوق الصورة
        k = st.slider("اختر حجم الكيرنل (Kernel Size):", 1, 15, 3, step=2)
        kernel = np.ones((k, k), np.uint8)

        if selected_operation == "Erosion":
            result = cv2.erode(binary, kernel, iterations=1)
        elif selected_operation == "Dilation":
            result = cv2.dilate(binary, kernel, iterations=1)
        elif selected_operation == "Opening":
            result = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
        elif selected_operation == "Closing":
            result = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)

        # عرض المقارنة قبل/بعد
        st.subheader(f"🔹 مقارنة Original / {selected_operation}")
        image_comparison(img1=binary, img2=result, label1="Original Binary", label2=selected_operation)

        # زر تحميل
        im_pil = Image.fromarray(result)
        buf = BytesIO()
        im_pil.save(buf, format="PNG")
        st.download_button(
            label=f"⬇️ تحميل صورة {selected_operation}",
            data=buf.getvalue(),
            file_name=f"{selected_operation.lower()}.png",
            mime="image/png"
        )

# =========================
# 6️⃣ Segmentation
# =========================
elif choice == "Segmentation":
    st.header("📌 Segmentation")

    # عرض الشرح العام دائمًا قبل رفع الصورة
    st.write("""
📌 **مقدمة عامة عن Segmentation**  
تجزئة الصور تهدف لفصل الكائنات (Objects) عن الخلفية، أو تقسيم الصورة إلى مناطق متشابهة (Segments).  
تُستخدم في الطب، السيارات ذاتية القيادة، ومعالجة الصور الصناعية.
    """)

    # اختيار طريقة التجزئة
    selected_method = st.selectbox("اختر طريقة التجزئة:", 
                                   ["Binary Thresholding", 
                                    "Binary Inverse Thresholding", 
                                    "Truncate Thresholding", 
                                    "To Zero Thresholding", 
                                    "To Zero Inverse Thresholding", 
                                    "Otsu", 
                                    "Adaptive Mean Thresholding", 
                                    "Adaptive Gaussian Thresholding",
                                    "K-Means"])

    # شروحات الطرق
    segmentation_desc = {
        "Binary Thresholding": "تحويل البكسلات إلى 0 أو 255 باستخدام قيمة محددة (ثنائية).",
        "Binary Inverse Thresholding": "مثل Binary لكن معكوس: القيم الكبيرة تصبح 0 والصغيرة تصبح 255.",
        "Truncate Thresholding": "القيم فوق العتبة يتم قطعها (Truncate) إلى قيمة العتبة.",
        "To Zero Thresholding": "القيم الأقل من العتبة تصبح 0، والبقية تبقى كما هي.",
        "To Zero Inverse Thresholding": "مثل To Zero لكن معكوسة.",
        "Otsu": "طريقة تلقائية تحدد أفضل قيمة Threshold لتقليل التباين داخل المجموعات.",
        "Adaptive Mean Thresholding": "حساب العتبة لكل منطقة محلية باستخدام المتوسط.",
        "Adaptive Gaussian Thresholding": "حساب العتبة لكل منطقة محلية باستخدام Gaussian.",
        "K-Means": "تجزئة الصورة إلى K مجموعات لونية باستخدام خوارزمية K-Means."
    }

    st.subheader(f"📖 شرح {selected_method}")
    st.write(segmentation_desc[selected_method])

    # رفع صورة واحدة مشتركة لجميع طرق التجزئة
    if 'seg_image' not in st.session_state:
        uploaded_file_seg = st.file_uploader(f"📤 ارفع صورة لتطبيق {selected_method}:", type=["jpg", "png", "jpeg"])
        if uploaded_file_seg is not None:
            img_seg = np.array(Image.open(uploaded_file_seg))
            if len(img_seg.shape) == 2:
                st.session_state.seg_image = cv2.cvtColor(img_seg, cv2.COLOR_GRAY2RGB)
            elif img_seg.shape[2] == 4:
                st.session_state.seg_image = cv2.cvtColor(img_seg, cv2.COLOR_BGRA2BGR)
            else:
                st.session_state.seg_image = img_seg.copy()
    else:
        img_seg = st.session_state.seg_image

    # إذا تم رفع الصورة، يمكن تطبيق التجزئة
    if 'seg_image' in st.session_state:
        gray = cv2.cvtColor(img_seg, cv2.COLOR_RGB2GRAY)

        # Thresholding methods
        if selected_method == "Binary Thresholding":
            th_value = st.slider("اختر قيمة Threshold:", 0, 255, 127)
            _, result = cv2.threshold(gray, th_value, 255, cv2.THRESH_BINARY)

        elif selected_method == "Binary Inverse Thresholding":
            th_value = st.slider("اختر قيمة Threshold:", 0, 255, 127)
            _, result = cv2.threshold(gray, th_value, 255, cv2.THRESH_BINARY_INV)

        elif selected_method == "Truncate Thresholding":
            th_value = st.slider("اختر قيمة Threshold:", 0, 255, 127)
            _, result = cv2.threshold(gray, th_value, 255, cv2.THRESH_TRUNC)

        elif selected_method == "To Zero Thresholding":
            th_value = st.slider("اختر قيمة Threshold:", 0, 255, 127)
            _, result = cv2.threshold(gray, th_value, 255, cv2.THRESH_TOZERO)

        elif selected_method == "To Zero Inverse Thresholding":
            th_value = st.slider("اختر قيمة Threshold:", 0, 255, 127)
            _, result = cv2.threshold(gray, th_value, 255, cv2.THRESH_TOZERO_INV)

        elif selected_method == "Otsu":
            _, result = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

        elif selected_method == "Adaptive Mean Thresholding":
            result = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                           cv2.THRESH_BINARY, 11, 2)

        elif selected_method == "Adaptive Gaussian Thresholding":
            result = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                           cv2.THRESH_BINARY, 11, 2)

        elif selected_method == "K-Means":
            K = st.slider("اختر عدد المجموعات (K):", 2, 10, 3)
            small_img = cv2.resize(img_seg, (128,128))
            Z = small_img.reshape((-1,3))
            Z = np.float32(Z)
            criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
            _, labels, centers = cv2.kmeans(Z, K, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
            centers = np.uint8(centers)
            segmented_small = centers[labels.flatten()]
            segmented_small = segmented_small.reshape((small_img.shape))
            result = cv2.resize(segmented_small, (img_seg.shape[1], img_seg.shape[0]))

        # عرض مقارنة قبل/بعد
        st.subheader(f"🔹 مقارنة Original / {selected_method}")
        if selected_method in ["Binary Thresholding", "Binary Inverse Thresholding",
                               "Truncate Thresholding", "To Zero Thresholding",
                               "To Zero Inverse Thresholding", "Otsu",
                               "Adaptive Mean Thresholding", "Adaptive Gaussian Thresholding"]:
            image_comparison(img1=gray, img2=result, label1="Original Gray", label2=selected_method)
        else:
            image_comparison(img1=img_seg, img2=result, label1="Original", label2=selected_method)

        # زر تحميل النتيجة
        im_pil = Image.fromarray(result)
        buf = BytesIO()
        im_pil.save(buf, format="PNG")
        st.download_button(
            label=f"⬇️ تحميل نتيجة {selected_method}",
            data=buf.getvalue(),
            file_name=f"{selected_method.lower().replace(' ', '_')}_segmentation.png",
            mime="image/png"
        )
# =========================
# 7️⃣ Image Compression
# =========================
elif choice == "Image Compression":
    st.header("📌 Image Compression")

    # شرح دائم قبل رفع الصورة
    st.write("""
📌 **مقدمة عامة عن ضغط الصور (Image Compression)**  
ضغط الصور يقلل من حجمها لتسهيل التخزين والنقل عبر الإنترنت.  
- **Lossless (بدون فقدان)**: يحتفظ بجميع البيانات (مثل PNG).  
- **Lossy (مع فقدان)**: يقلل من التفاصيل للتقليل من الحجم (مثل JPEG).  
- **DCT-based Compression**: استخدام تحويل فورييه المتقطع لتقليل التفاصيل غير المهمة.
    """)

    # اختيار طريقة الضغط
    compression_method = st.selectbox(
        "اختر طريقة الضغط:",
        ["DCT (Transform-based)", "JPEG (Lossy)", "PNG (Lossless)"]
    )

    # رفع صورة واحدة مشتركة لجميع طرق الضغط
    if 'compress_image' not in st.session_state:
        uploaded_file_compress = st.file_uploader("📤 ارفع صورة لتطبيق الضغط:", type=["jpg", "png", "jpeg"])
        if uploaded_file_compress is not None:
            img_compress = np.array(Image.open(uploaded_file_compress))
            if len(img_compress.shape) == 2:
                st.session_state.compress_image = cv2.cvtColor(img_compress, cv2.COLOR_GRAY2RGB)
            elif img_compress.shape[2] == 4:
                st.session_state.compress_image = cv2.cvtColor(img_compress, cv2.COLOR_BGRA2BGR)
            else:
                st.session_state.compress_image = img_compress.copy()
    else:
        img_compress = st.session_state.compress_image

    # إذا تم رفع الصورة، عرض خيارات الضغط
    if 'compress_image' in st.session_state:
        # التحكم والعناصر فوق الصور
        if compression_method == "DCT (Transform-based)":
            keep_ratio = st.slider("اختر نسبة الاحتفاظ بالترددات (%) - كلما قلت زاد الضغط:", 1, 100, 20)
        elif compression_method == "JPEG (Lossy)":
            jpeg_quality = st.slider("اختر جودة JPEG (%):", 1, 100, 50)
        elif compression_method == "PNG (Lossless)":
            st.write("PNG ضغط بدون فقدان، لا يوجد عناصر تحكم إضافية.")

        # تحويل للصورة الرمادية إذا لزم الأمر
        gray_compress = cv2.cvtColor(img_compress, cv2.COLOR_RGB2GRAY)

        # تطبيق الضغط حسب الطريقة
        if compression_method == "DCT (Transform-based)":
            img_f = np.float32(gray_compress) / 255.0
            dct = cv2.dct(img_f)
            # تصفير القيم الصغيرة
            h, w = dct.shape
            mask = np.zeros((h, w), np.uint8)
            keep_h, keep_w = h * keep_ratio // 100, w * keep_ratio // 100
            mask[:keep_h, :keep_w] = 1
            dct_compressed = dct * mask
            img_reconstructed = cv2.idct(dct_compressed)
            img_reconstructed = np.clip(img_reconstructed * 255, 0, 255).astype(np.uint8)

        elif compression_method == "JPEG (Lossy)":
            im_pil = Image.fromarray(cv2.cvtColor(img_compress, cv2.COLOR_RGB2BGR))
            buf = BytesIO()
            im_pil.save(buf, format="JPEG", quality=jpeg_quality)
            buf.seek(0)
            img_reconstructed = np.array(Image.open(buf))

        elif compression_method == "PNG (Lossless)":
            img_reconstructed = img_compress.copy()

        # عرض مقارنة Before / After
        st.subheader(f"🔹 مقارنة Original / {compression_method}")
        image_comparison(img1=img_compress, img2=img_reconstructed, label1="Original", label2="Compressed")

        # زر تحميل
        im_pil = Image.fromarray(img_reconstructed)
        buf = BytesIO()
        if compression_method == "JPEG (Lossy)":
            im_pil.save(buf, format="JPEG", quality=jpeg_quality)
            file_name = "compressed.jpg"
        elif compression_method == "PNG (Lossless)":
            im_pil.save(buf, format="PNG")
            file_name = "compressed.png"
        else:  # DCT
            im_pil.save(buf, format="PNG")
            file_name = "compressed_dct.png"

        st.download_button(
            label=f"⬇️ تحميل الصورة المضغوطة ({compression_method})",
            data=buf.getvalue(),
            file_name=file_name,
            mime="image/png" if file_name.endswith(".png") else "image/jpeg"
        )
