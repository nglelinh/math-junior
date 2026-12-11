---
layout: thtt_article
title: "Sử dụng tỉ số lượng giác để giải bài toán bất đẳng thức hình học"
slug: "01-su-dung-ti-so-luong-giac-de-giai-bai-toan-bat-dang-thuc-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Hải Dương (GV trường THCS Chu Mạnh Trinh, Văn Giang, Hưng Yên)"
issue: 365
month: "11"
year: 2007
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/365/01-su-dung-ti-so-luong-giac-de-giai-bai-toan-bat-dang-thuc-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Bài toán bất đẳng thức hình học đã được đề cập bằng nhiều phương pháp khác nhau. Trong bài viết này, ta vận dụng tỉ số lượng giác của góc nhọn để giải một số bài toán bất đẳng thức hình học ở bậc THCS, giúp mở rộng góc nhìn và cách suy luận.

Trước hết nhắc lại hai nhận xét cơ bản (SGK Toán 9, tập một, trang 78):
- Với $0^\circ < \alpha < 90^\circ$ thì $\sin^2\alpha + \cos^2\alpha = 1$; $0 < \sin\alpha < 1$; $0 < \cos\alpha < 1$.
- Với $0^\circ < \alpha \le \beta < 90^\circ$ thì $\sin\alpha \le \sin\beta$, $\tan\alpha \le \tan\beta$, $\cos\alpha \ge \cos\beta$, $\cot\alpha \ge \cot\beta$ (và chiều ngược lại cũng đúng).

### Bài toán 1

*Chứng minh rằng với hai cung nhỏ trong một đường tròn, cung lớn hơn căng dây lớn hơn; ngược lại, dây lớn hơn căng cung lớn hơn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/bdt-hinh-hoc-h1.svg' | relative_url }}" alt="Hình 1 — Hai dây AB và CD trong đường tròn (O; R)">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Xét đường tròn $(O; R)$ cùng hai dây $AB$ và $CD$. Kẻ $OH \perp AB$, $OK \perp CD$ thì $CK = KD$ và $AH = HB$. Ta có:

$$AB = 2HB = 2R\sin O_2, \qquad CD = 2KD = 2R\sin O_1.$$

Do đó:

$$\widehat{AB} > \widehat{CD} \Leftrightarrow \widehat{AOB} > \widehat{COD} \Leftrightarrow \widehat{O}_2 > \widehat{O}_1 \Leftrightarrow \sin O_2 > \sin O_1 \Leftrightarrow AB > CD. \quad \square$$

### Bài toán 2

*Chứng minh rằng trong các tam giác cân có cùng diện tích, tam giác có cạnh đáy nhỏ hơn thì góc ở đỉnh nhỏ hơn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/bdt-hinh-hoc-h2.svg' | relative_url }}" alt="Hình 2 — Tam giác ABC cân tại A, đường cao AH">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Xét tam giác $ABC$ cân tại $A$ có diện tích $S$ không đổi, kẻ đường cao $AH$. Trong tam giác vuông $AHC$:

$$AH = HC \cdot \cot\frac{A}{2} = \frac{1}{2}BC \cdot \cot\frac{A}{2}.$$

Suy ra

$$S = \frac{1}{2}BC \cdot AH = \frac{1}{4}BC^2 \cdot \cot\frac{A}{2}.$$

Vì $S$ không đổi nên $BC$ nhỏ nhất $\Leftrightarrow \cot\dfrac{A}{2}$ lớn nhất $\Leftrightarrow \widehat{BAC}$ nhỏ nhất. $\square$

### Bài toán 3

*Cho điểm $M$ cố định trên đoạn thẳng $AB$. Trên cùng nửa mặt phẳng bờ $AB$, vẽ các tia $Ax, By \perp AB$. Một góc vuông đỉnh $M$ thay đổi cắt hai tia $Ax, By$ lần lượt tại $C, D$. Xác định vị trí $C, D$ để tam giác $MCD$ có diện tích nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/bdt-hinh-hoc-h3.svg' | relative_url }}" alt="Hình 3 — Góc vuông đỉnh M cắt tia Ax, By tại C, D">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Đặt $\widehat{AMC} = \widehat{BDM} = \alpha$, ta có $MC = \dfrac{AM}{\cos\alpha}$ và $MD = \dfrac{MB}{\sin\alpha}$. Khi đó:

$$S_{MCD} = \frac{1}{2}MC \cdot MD = \frac{MA \cdot MB}{2\sin\alpha \cos\alpha}.$$

Áp dụng bất đẳng thức Cauchy cho hai số dương $\sin\alpha, \cos\alpha$:

$$S_{MCD} \ge \frac{MA \cdot MB}{\sin^2\alpha + \cos^2\alpha} = MA \cdot MB.$$

Đẳng thức xảy ra khi $\sin\alpha = \cos\alpha \Leftrightarrow \alpha = 45^\circ$. Vậy $\min S_{MCD} = MA \cdot MB$, đạt được khi $C \in Ax, D \in By$ sao cho $AC = AM$ và $BD = BM$. $\square$

### Bài toán 4

*Cho hai đường tròn $(O; R)$ và $(O'; R')$ tiếp xúc ngoài nhau tại $A$. Qua $A$ vẽ hai tia vuông góc với nhau, lần lượt cắt $(O; R)$ và $(O'; R')$ tại $B$ và $C$. Xác định vị trí hai tia đó để tam giác $ABC$ có diện tích lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/bdt-hinh-hoc-h4.svg' | relative_url }}" alt="Hình 4 — Hai đường tròn (O; R) và (O'; R') tiếp xúc ngoài tại A">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Kẻ $OD \perp AB$, $O'E \perp AC$. Đặt $\widehat{AOD} = \widehat{O'AE} = \alpha$ ($0^\circ < \alpha < 90^\circ$), suy ra $AB = 2AD = 2R\sin\alpha$ và $AC = 2AE = 2R'\cos\alpha$. Do đó:

$$S_{ABC} = \frac{1}{2}AB \cdot AC = R R' \cdot 2\sin\alpha\cos\alpha \le R R'(\sin^2\alpha + \cos^2\alpha) = R R'.$$

Đẳng thức xảy ra khi $\sin\alpha = \cos\alpha \Leftrightarrow \alpha = 45^\circ$. Vậy $\max S_{ABC} = RR'$ khi các tia $AB, AC$ lần lượt tạo với $AO, AO'$ góc $\widehat{OAB} = \widehat{O'AC} = 45^\circ$. $\square$

### Bài toán 5

*Cho hình chữ nhật $ABCD$ có $BC = 1$ và $AB = 3$. Trên cạnh $AB$ lấy điểm $N$ sao cho $0{,}2 < AN < 1$. Đường trung trực của $DN$ cắt $AD, DC$ lần lượt tại $E, F$. Chứng minh rằng $S_{EFD} \ge \dfrac{2\sqrt{3}}{9}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/bdt-hinh-hoc-h5.svg' | relative_url }}" alt="Hình 5 — Hình chữ nhật ABCD và đường trung trực EF của DN">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Đặt $\widehat{EFD} = \alpha$ ($0^\circ < \alpha < 90^\circ$) thì $\widehat{ADN} = \alpha$. Gọi $M = DN \cap EF$, ta có:

$$MD = \frac{1}{2}DN = \frac{1}{2}\cdot\frac{AD}{\cos\alpha} = \frac{1}{2\cos\alpha},$$

$$EF = ME + MF = MD(\tan\alpha + \cot\alpha) = \frac{1}{2\sin\alpha\cos^2\alpha},$$

$$S_{EFD} = \frac{1}{2}EF \cdot MD = \frac{1}{8\sin\alpha\cos^3\alpha}.$$

Áp dụng bất đẳng thức Cauchy cho bốn số dương $\sin^2\alpha, \dfrac{\cos^2\alpha}{3}, \dfrac{\cos^2\alpha}{3}, \dfrac{\cos^2\alpha}{3}$:

$$\sin^2\alpha \cdot \frac{\cos^2\alpha}{3} \cdot \frac{\cos^2\alpha}{3} \cdot \frac{\cos^2\alpha}{3} \le \left(\frac{\sin^2\alpha + \cos^2\alpha}{4}\right)^4 \Leftrightarrow \frac{\sin^2\alpha\cos^6\alpha}{27} \le \frac{1}{256} \Leftrightarrow \frac{1}{8\sin\alpha\cos^3\alpha} \ge \frac{2\sqrt{3}}{9}.$$

Đẳng thức xảy ra khi $\sin\alpha = \dfrac{\cos\alpha}{\sqrt{3}} \Leftrightarrow \alpha = 30^\circ$. $\square$

### Bài tập tự luyện

- **Bài 1.** Cho đường tròn $(O; R)$. Hai dây $AB$ và $CD$ cắt nhau tại điểm $P$ ở ngoài đường tròn. Biết $\widehat{APO} > \widehat{CPO}$, hãy so sánh khoảng cách từ $O$ đến $AB$ và $CD$.
- **Bài 2.** Cho đường tròn $(O; R)$ và điểm $P$ nằm trong đường tròn. Hai dây $APB$ và $CPD$ thay đổi nhưng luôn vuông góc với nhau. Tìm giá trị lớn nhất của diện tích tứ giác $ACBD$.
- **Bài 3.** Hai anh em chia một miếng đất hình tam giác thành hai phần có diện tích bằng nhau bằng một bờ rào ngắn nhất. Tính độ dài bờ rào đó theo diện tích và góc nhỏ nhất của tam giác.
