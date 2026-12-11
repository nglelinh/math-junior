---
layout: thtt_article
title: "Khai thác một bất đẳng thức hình học"
slug: "05-khai-thac-mot-bat-dang-thuc-hinh-hoc"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Ngô Quang Việt (GV THPT NK Quảng Bình)"
issue: 314
month: "08"
year: 2003
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/314/05-khai-thac-mot-bat-dang-thuc-hinh-hoc/
---

Khi nghiên cứu hình học ta thường phải xét một bài toán từ nhiều góc độ khác nhau để cố tìm ra một cái gì mới trong những cái đã biết rồi. Nếu gặp bài toán với tính khái quát cao thì khi xét những trường hợp riêng ta gặp lại một số kết quả đã biết, hoặc cả kết quả mới, nhưng chúng có những mối liên hệ với nhau, lúc đó ta có một cách nhìn các sự kiện riêng phong phú, đa dạng trong một thể thống nhất. Xin minh họa bằng các ví dụ dưới đây khi khai thác một bất đẳng thức (BĐT) hình học.

### I. Bài toán gốc

*Giả sử điểm $M$ nằm trong tam giác $ABC$. Đặt $\alpha = \widehat{BMC}$, $\beta = \widehat{CMA}$, $\gamma = \widehat{AMB}$. Chứng minh rằng với điểm $N$ bất kì (nằm trong mặt phẳng $ABC$) luôn có bất đẳng thức:*
$$NA\sin\alpha + NB\sin\beta + NC\sin\gamma \ge MA\sin\alpha + MB\sin\beta + MC\sin\gamma \qquad (1)$$
*Đẳng thức xảy ra khi và chỉ khi $N$ trùng với $M$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/khai-thac-bdt-tam-giac-mn.svg' | relative_url }}" alt="Tam giác ABC với điểm M bên trong và điểm N bất kì">
  <figcaption>Hình vẽ bài toán gốc</figcaption>
</figure>

**Chứng minh** *(của TS Nguyễn Minh Hà: bài tập 5.34 trong quyển sách Toán nâng cao Hình học 10, tác giả: Nguyễn Minh Hà, Nguyễn Xuân Bình, NXB Giáo dục)*.

Biến đổi:
$$NA = \frac{NA \cdot MA}{MA} \ge \frac{\overrightarrow{NA} \cdot \overrightarrow{MA}}{MA} = \frac{(\overrightarrow{NM} + \overrightarrow{MA})\overrightarrow{MA}}{MA} = \frac{\overrightarrow{NM} \cdot \overrightarrow{MA}}{MA} + MA.$$
Tương tự đối với $NB$ và $NC$, từ đó:
$$NA\sin\alpha + NB\sin\beta + NC\sin\gamma \ge \overrightarrow{NM}\left(\frac{\overrightarrow{MA}}{MA}\sin\alpha + \frac{\overrightarrow{MB}}{MB}\sin\beta + \frac{\overrightarrow{MC}}{MC}\sin\gamma\right) + (MA\sin\alpha + MB\sin\beta + MC\sin\gamma) \qquad (2)$$
Vì
$$\frac{\overrightarrow{MA}}{MA}\sin\alpha + \frac{\overrightarrow{MB}}{MB}\sin\beta + \frac{\overrightarrow{MC}}{MC}\sin\gamma = \frac{2}{MA \cdot MB \cdot MC}\left(S_{MBC}\overrightarrow{MA} + S_{MCA}\overrightarrow{MB} + S_{MAB}\overrightarrow{MC}\right) = \vec{0} \qquad (3)$$
(biểu thức vectơ trong ngoặc bằng $\vec{0}$ đã có trong nhiều tài liệu, bạn đọc tự chứng minh). Từ $(2)$ và $(3)$ suy ra điều phải chứng minh.

Đẳng thức xảy ra khi $NA \cdot MA = \overrightarrow{NA} \cdot \overrightarrow{MA}$, $NB \cdot MB = \overrightarrow{NB} \cdot \overrightarrow{MB}$, $NC \cdot MC = \overrightarrow{NC} \cdot \overrightarrow{MC} \iff N$ trùng với $M$.

### II. Khai thác bài toán gốc trong hình học phẳng

Khi cho $M$ (nằm trong $\triangle ABC$) hoặc $N$ trùng với các điểm đặc biệt trong $\triangle ABC$ ta được các bất đẳng thức trong các trường hợp riêng. Kí hiệu $a = BC$, $b = CA$, $c = AB$, $a + b + c = 2p$ và $m_a, m_b, m_c$ là độ dài ba đường trung tuyến xuất phát từ $A, B, C$. Gọi $G, H, I, Q, R$ lần lượt là trọng tâm, trực tâm, tâm đường tròn nội tiếp, tâm và bán kính đường tròn ngoại tiếp $\triangle ABC$.

1. Nếu tam giác $ABC$ có các góc đều nhỏ hơn $120^\circ$ thì tồn tại điểm $T$ (điểm Toricelli) nằm trong tam giác mà nhìn các cạnh $AB, BC, CA$ cùng dưới một góc $120^\circ$. Lúc đó với điểm $N$ bất kì ta có:
   $$NA + NB + NC \ge TA + TB + TC.$$
2. Xét $\triangle ABC$ bất kì, cho $M$ trùng với tâm $I$. Lúc đó dễ thấy $\sin\alpha = \cos(A/2)$, $\sin\beta = \cos(B/2)$, $\sin\gamma = \cos(C/2)$ và vế phải của $(1)$ trở thành $IA\cos(A/2) + IB\cos(B/2) + IC\cos(C/2) = p$.
   - **2a)** Khi cho $N$ trùng với $G$ có BĐT:
     $$m_a\cos(A/2) + m_b\cos(B/2) + m_c\cos(C/2) \ge \frac{3p}{2} \quad \text{*(tức } \frac{2}{3}(m_a\cos\frac{A}{2}+\dots) \ge p\text{)*}.$$
   - **2b)** Khi cho $N$ trùng với tâm $Q$ có BĐT:
     $$\cos(A/2) + \cos(B/2) + \cos(C/2) \ge \frac{p}{R}.$$
   - **2c)** Khi cho $N$ trùng với $H$ có BĐT:
     $$\cos A \cos(A/2) + \cos B \cos(B/2) + \cos C \cos(C/2) \ge \frac{p}{2R}.$$
3. Xét $\triangle ABC$ có ba góc nhọn, cho $M$ trùng với trực tâm $H$. Lúc đó $\sin\alpha = \sin A$, $\sin\beta = \sin B$, $\sin\gamma = \sin C$ và $HA\sin\alpha = 2R\sin A\cos A = a\cos A$. Tương tự $HB\sin\beta = b\cos B$, $HC\sin\gamma = c\cos C$. Vế phải của $(1)$ trở thành $a\cos A + b\cos B + c\cos C$.
   - **3a)** Khi cho $N$ trùng với tâm $I$ có BĐT:
     $$(b + c - a)\sin(A/2) + (a + c - b)\sin(B/2) + (b + a - c)\sin(C/2) \ge a\cos A + b\cos B + c\cos C.$$
   - **3b)** Khi cho $N$ trùng với tâm $Q$ có BĐT:
     $$a\cos A + b\cos B + c\cos C \le p.$$
   - **3c)** Khi cho $N$ trùng với $G$ có BĐT:
     $$2(m_a\sin A + m_b\sin B + m_c\sin C) \ge 3(a\cos A + b\cos B + c\cos C).$$
4. Xét $\triangle ABC$ có ba góc nhọn, cho $M$ trùng với tâm $Q$. Lúc đó vế phải của $(1)$ trở thành $R(\sin 2A + \sin 2B + \sin 2C)$.
   - **4a)** Khi cho $N$ trùng với $G$ có BĐT:
     $$2(m_a\sin 2A + m_b\sin 2B + m_c\sin 2C) \ge 3R(\sin 2A + \sin 2B + \sin 2C).$$
   - **4b)** Khi cho $N$ trùng với tâm $I$ có BĐT:
     $$(b + c - a)\cos A\sin(A/2) + (a + c - b)\cos B\sin(B/2) + (a + b - c)\cos C\sin(C/2) \ge \frac{R}{2}(\sin 2A + \sin 2B + \sin 2C).$$
   - **4c)** Khi cho $N$ trùng với trực tâm $H$ có BĐT:
     $$2(\cos A\sin 2A + \cos B\sin 2B + \cos C\sin 2C) \ge \sin 2A + \sin 2B + \sin 2C.$$
5. Cho điểm $M$ nằm trong $\triangle ABC$ và điểm $N$ bất kì. Ta có $S_a = S_{MBC} = (MB \cdot MC \cdot \sin\alpha)/2$. Tương tự với $S_b = S_{MCA}$, $S_c = S_{MAB}$. Nhân theo từng vế của $(1)$ ở bài toán gốc được BĐT:
   $$S_a \cdot MA \cdot NA + S_b \cdot MB \cdot NB + S_c \cdot MC \cdot NC \ge S_a \cdot MA^2 + S_b \cdot MB^2 + S_c \cdot MC^2.$$
   - **5a)** Khi $M$ trùng với trọng tâm $G$ thì $S_a = S_b = S_c = \dfrac{1}{3}S_{ABC}$ nên có BĐT:
     $$GA \cdot NA + GB \cdot NB + GC \cdot NC \ge GA^2 + GB^2 + GC^2.$$
   - **5b)** Khi $N$ trùng với tâm $Q$ có BĐT:
     $$R(GA + GB + GC) \ge GA^2 + GB^2 + GC^2 \Rightarrow 2R(m_a + m_b + m_c) \ge a^2 + b^2 + c^2.$$
   - **5c)** Khi $N$ trùng với trực tâm $H$ có BĐT:
     $$4R(m_a\cos A + m_b\cos B + m_c\cos C) \ge a^2 + b^2 + c^2.$$

### III. Khai thác bài toán gốc trong không gian

Xin trình bày tóm tắt những kết quả tương tự trong không gian.

**Bài toán gốc.** Giả sử điểm $M$ nằm trong tứ diện $ABCD$. Đặt $V_a = V_{MBCD}$, $V_b = V_{MACD}$, $V_c = V_{MABD}$, $V_d = V_{MABC}$. Với điểm $N$ bất kì luôn có BĐT:
$$V_a \cdot MA \cdot NA + V_b \cdot MB \cdot NB + V_c \cdot MC \cdot NC + V_d \cdot MD \cdot ND \ge V_a \cdot MA^2 + V_b \cdot MB^2 + V_c \cdot MC^2 + V_d \cdot MD^2.$$

Từ bài toán gốc trên ta có các BĐT sau, trong đó $G, V, R$ theo thứ tự là trọng tâm, thể tích tứ diện $ABCD$ và bán kính mặt cầu ngoại tiếp tứ diện $ABCD$:
1. $R(GA + GB + GC + GD) \ge GA^2 + GB^2 + GC^2 + GD^2$.
2. $V_a \cdot MA + V_b \cdot MB + V_c \cdot MC + V_d \cdot MD \le R \cdot V$.

Việc tìm thêm một số bất đẳng thức nữa xin dành cho bạn đọc. Một số bất đẳng thức trong hình học phẳng nêu trên đã có ở bài viết *Một bất đẳng thức mới trong tam giác* của tác giả Nguyễn Thế Phương đăng trong THTT số 225 (3/1996).
