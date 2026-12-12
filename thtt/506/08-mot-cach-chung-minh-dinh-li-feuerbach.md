---
layout: thtt_article
title: "Một cách chứng minh định lí Feuerbach"
slug: 08-mot-cach-chung-minh-dinh-li-feuerbach
section: "Bạn đọc trao đổi"
author: "Lê Quang Chiêu (Hà Nội)"
issue: 506
month: "08"
year: 2019
magazine_pages: "31–33"
pages: [34, 35, 36]
lang: vi
permalink: /thtt/506/08-mot-cach-chung-minh-dinh-li-feuerbach/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/photos/header-ban-doc-trao-doi.webp' | relative_url }}" alt="Mục Bạn đọc trao đổi">
</figure>

## §1. Định lí Feuerbach

*Đường tròn chín điểm Euler của một tam giác không đều tiếp xúc với đường tròn nội tiếp và với mỗi một trong các đường tròn bàng tiếp với tam giác.*

Những chứng minh trước đây đều không thuộc chương trình THPT. Xét thấy "phổ thông hóa" thêm một định lí là giúp bạn đọc thêm công cụ để làm toán, chúng tôi đề nghị cách chứng minh này, tuy không mới về kiến thức nhưng mới về cách tiếp cận vấn đề.

### Chứng minh

Cho một tam giác $ABC$ ($BC = a$, $AC = b$, $AB = c$, $p = \dfrac{1}{2}(a + b + c)$). Gọi $M, N, P$ lần lượt là trung điểm của các cạnh $BC, CA, AB$; $AA', BB', CC'$ là các đường cao; $w, I, J, K, L$ lần lượt là tâm của các đường tròn: chín điểm Euler (viết tắt là 9E), đường tròn nội tiếp và các đường tròn bàng tiếp trong các góc $A, B, C$; $\rho$ và $r$ là bán kính của các đường tròn 9E và đường tròn nội tiếp tam giác (h.1).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-13-feuerbach-1.svg' | relative_url }}" alt="Hình 1: Định lí Feuerbach trường hợp góc B > góc C">
<figcaption>Hình 1 (h.1): Trường hợp $\widehat{B} > \widehat{C}$.</figcaption>
</figure>

#### 1) Xét đường tròn bàng tiếp tâm $J$

**1a) Trường hợp $\widehat{B} > \widehat{C}$.** Gọi $D$ và $D'$ là các tiếp điểm của các đường tròn $(I)$ và $(J)$ với $BC$, ta có $BD = CD' = p - b$ nên $MD = MD'$. Kẻ đường phân giác trong $AK$ của $\widehat{BAC}$, khi đó

$$\frac{KB}{KC} = \frac{AB}{AC} = \frac{c}{b} < 1 \Rightarrow KB < KC \Leftrightarrow 2KB < BC \Leftrightarrow KB < MB,$$

tức là $K$ thuộc đoạn $MB$. Lại có $AA' \parallel ID$ (cùng vuông góc với $BC$):

$$\frac{KA'}{KD} = \frac{AA'}{ID} > 2 \Rightarrow KA' > 2KD \Rightarrow MA' > KA' > KD \Rightarrow D \text{ thuộc đoạn } MA',$$

tức là $D$ thuộc miền trong của 9E. Mà $M$ là trung điểm $DD'$, đường tròn 9E đi qua $M$ và $A'$ nên $D'$ thuộc miền ngoài của 9E. Lấy $V$ là điểm chia trong đoạn $MA'$, ta được

$$\frac{VA'}{VM} = \frac{D'A'}{DM} = k \quad (k > 1).$$

Do đó:

$$\frac{VA' + VM}{VM} = k + 1 \Rightarrow VM = \frac{MA'}{k + 1} \qquad (1)$$

$$\frac{D'A' - D'M}{D'M} = k - 1 \Rightarrow D'M = \frac{MA'}{k - 1}. \qquad (2)$$

So sánh (1) và (2) suy ra $D'M > VM$, do đó $2D'M > D'M + VM \Leftrightarrow 2D'M > D'V$. Lấy $U$ là trung điểm của $D'V$: $2D'M > 2D'U \Leftrightarrow D'M > D'U$ nên $U$ cũng nằm ngoài 9E.

Qua $U$ dựng tiếp tuyến $UT_a$ với $(J)$ ta được $UT_a = UD'$. Theo cách dựng, $(A'MVD')$ là hàng điểm điều hòa nên $\overline{UV}^2 = \overline{UA'} \cdot \overline{UM} = \overline{UD'}^2$. Hệ thức kép này chứng tỏ $\mathcal{P}_{U/(J)} = \mathcal{P}_{U/(w)}$ và $UT_a$ là tiếp tuyến chung của $(J)$ và $(w)$. Tức là $(J)$ và $(w)$ tiếp xúc ngoài với nhau tại $T_a$.

**1b) $\widehat{B} > 90^\circ$.** $H$ và các trung điểm $A_2, B_2, C_2$ của $HA, HB, HC$ nằm ngoài tam giác $ABC$ (h.2). Các bước chứng minh tuần tự được lặp lại và kết quả là $(w)$ tiếp xúc với $(J)$ tại $T_a$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-14-feuerbach-2.svg' | relative_url }}" alt="Hình 2: Định lí Feuerbach trường hợp góc B > 90 độ">
<figcaption>Hình 2 (h.2): Trường hợp $\widehat{B} > 90^\circ$.</figcaption>
</figure>

**1c) $\widehat{B} = 90^\circ$.** $H, A', C'$ trùng với $B$; $A_2, B_2, C_2$ lần lượt trùng với $P, B, M$. Đường tròn 9E "thu về" đường tròn 5 điểm Euler $(BMNB'P)$. Các bước chứng minh tuần tự lặp lại và $(w)$ vẫn tiếp xúc với $(J)$ tại $T_a$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-15-feuerbach-vuong.svg' | relative_url }}" alt="Trường hợp tam giác vuông tại B">
<figcaption>Trường hợp $\widehat{B} = 90^\circ$.</figcaption>
</figure>

**1d)** Khi $\widehat{B} = \widehat{C}$, tam giác $ABC$ cân tại $A$; $D, D'$ và $T_a$ trùng với $M$, tiếp điểm của $(w)$ và $(J)$.

**1e)** Khi $\widehat{A} = \widehat{B} = \widehat{C} = 60^\circ$, tam giác $ABC$ đều, $(w)$ trùng với $(I)$, sự tiếp xúc không tồn tại.

Chứng minh tương tự cũng được $(w)$ tiếp xúc với mỗi đường tròn $(K)$ và $(L)$.

#### 2) Xét đường tròn nội tiếp tâm $I$

Trên đường thẳng $wI$ luôn luôn tìm được điểm $S$ chia trong và điểm $T_o$ chia ngoài theo cùng tỉ số $\dfrac{\rho}{r} > 1$. Ta thấy ngay $T_o$ là điểm tiếp xúc trong của đường tròn 9E và đường tròn nội tiếp tâm $I$. Bài toán đã được chứng minh xong.

#### 3) Nhận xét

Các nhà toán học thường áp dụng phép nghịch đảo hoặc toán giải tích để chứng minh định lí Feuerbach. Năm 1979, cố giáo sư người Nga P. S. Modenov dùng công cụ số phức (Ví dụ 32 trang 180 cuốn *Những bài toán về hình học*, NXB Khoa học Mát-xcơ-va, 1979) dựng đủ **13 điểm** đặc biệt trên đường tròn chín điểm Euler: 3 trung điểm cạnh $A_0, B_0, C_0$; 3 chân đường cao $A_1, B_1, C_1$; 3 trung điểm $A_2, B_2, C_2$ của $AH, BH, CH$; và 4 tiếp điểm $\phi_0, \phi_1, \phi_2, \phi_3$ với đường tròn nội tiếp và ba đường tròn bàng tiếp.

## §2. Ba đường tròn 9 điểm Euler thứ cấp

Tại bài *"Phép đối xứng nghịch và đường tròn Euler"* đã đăng trên Tạp chí Toán học và Tuổi trẻ số 487 (1-2018), chúng ta đã nghiên cứu đầy đủ:

- Mỗi tam giác $ABC$ sở hữu một đường tròn 9E có tâm $w$ (trung điểm $OH$), bán kính $\rho = \dfrac{R}{2}$.
- Mỗi đường tròn 9E lại sở hữu **ba đường tròn thứ cấp** có cùng bán kính $\rho = \dfrac{R}{2}$ có các tâm là $w_a, w_b, w_c$ thuộc các đường phân giác $AI, BI, CI$. Từ đó suy ra: *Ba đường tròn thứ cấp của đường tròn chín điểm Euler tiếp xúc với đường tròn nội tiếp tam giác.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-16-feuerbach-thu-cap.svg' | relative_url }}" alt="Ba đường tròn 9 điểm Euler thứ cấp tiếp xúc đường tròn nội tiếp">
<figcaption>Ba đường tròn 9 điểm Euler thứ cấp tiếp xúc trong với đường tròn nội tiếp $(I)$.</figcaption>
</figure>

**Chứng minh.** Trên các đường phân giác trong $AI, BI, CI$, lấy những điểm $T_{w_a}, T_{w_b}, T_{w_c}$ chia ngoài các đoạn $w_aI, w_bI, w_cI$ theo tỉ số $\dfrac{\rho}{r} = \dfrac{R}{2r}$; ta thấy đó là ba điểm tiếp xúc trong của ba đường tròn thứ cấp Euler với đường tròn nội tiếp $(I)$ (theo kết quả tại §1, mục 2), qua đó đóng góp thêm cùng Feuerbach đưa con số 13 tiếp điểm lên thành **16**.
