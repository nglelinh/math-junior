---
layout: thtt_article
title: "Ứng dụng hình học để giải một số bài toán đại số"
slug: "02-ung-dung-hinh-hoc-de-giai-mot-so-bai-toan-dai-so"
section: "Dành cho Trung học cơ sở"
author: "Lê Bá Hoàng (Phòng GD–ĐT Tx. Hồng Lĩnh, Hà Tĩnh)"
issue: 362
month: "08"
year: 2007
magazine_pages: "1–2, tiếp tr. 28"
pages: "1–2, 28"
lang: vi
permalink: /thtt/362/02-ung-dung-hinh-hoc-de-giai-mot-so-bai-toan-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Việc ứng dụng hình học để giải bài toán đại số ở chương trình THCS quả là còn khá mới mẻ và lạ lẫm đối với học sinh. Nhưng việc ứng dụng này nhiều khi mang lại cho người học kết quả khá thú vị với lời giải ngắn gọn và độc đáo. Xin mời các bạn đọc và tham khảo vài ví dụ sau đây:

### Thí dụ 1

*Cho hai số dương $a$ và $b$. Chứng minh rằng $\sqrt{a} + \sqrt{b} > \sqrt{a + b}$.*

**Lời giải.** Nhận thấy $(\sqrt{a})^2 = a$; $(\sqrt{b})^2 = b$ nên ta nghĩ đến việc tạo ra tam giác $ABC$ vuông tại $A$ có cạnh $AB = \sqrt{a}$; $AC = \sqrt{b}$. Khi đó theo định lí Pythagore ta có $BC = \sqrt{a + b}$. Do $AB + AC > BC$ nên $\sqrt{a} + \sqrt{b} > \sqrt{a + b}$. $\square$

### Thí dụ 2

*Cho các số thực dương $a, b, c$ với $b > c$. Chứng minh rằng*

$$\sqrt{a^2 + b^2} - \sqrt{a^2 + c^2} < b - c.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 2">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Từ các biểu thức $\sqrt{a^2 + b^2}$, $\sqrt{a^2 + c^2}$ và các số dương $a, b, c$ ta nghĩ đến việc tạo ra các tam giác vuông $HAB$ và $HBC$ có hai cạnh góc vuông tương ứng là $a, c$ và $a, b$ (h. 1). Khi đó ta có $AB = \sqrt{a^2 + c^2}$, $BC = \sqrt{a^2 + b^2}$. Do $b > c > 0$ nên $BC > AB$, $HC > AH$. Bài toán đưa về chứng minh rằng $BC - AB < HC - HA$.

Trên $HC, BC$ lần lượt lấy các điểm $M, N$ sao cho $HM = AH$, $BN = AB$. Dễ thấy $AB = MB = BN$ suy ra $\triangle BMN$ cân tại $B$ nên $\widehat{M_1} = \widehat{N_1}$. Mặt khác $\widehat{N_1} + \widehat{N_2} = \widehat{M_1} + \widehat{M_2} + \widehat{M_3} = 180^\circ$ nên $\widehat{N_2} > \widehat{M_3} \iff BC - AB < HC - HA$. $\square$

### Thí dụ 3

*Cho các số thực dương $a, b, c$. Chứng minh rằng $\sqrt{a^2 + b^2} \cdot \sqrt{b^2 + c^2} \ge b(a + c)$. Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 3">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Vẽ tam giác $AHB$ vuông tại $H$ với $AH = a, BH = b$. Trên tia đối của tia $HA$ lấy điểm $C$ sao cho $HC = c$. Nối $B$ với $C$ (h. 2). Hạ $AK$ vuông góc với $BC$. Khi đó ta có

$$2S_{ABC} = BH \cdot AC = AK \cdot BC \le AB \cdot BC$$

hay $b(a + c) \le \sqrt{a^2 + b^2} \cdot \sqrt{b^2 + c^2}$.

Dấu "$=$" xảy ra khi và chỉ khi $AK = AB \iff K \equiv B \iff \triangle ABC$ vuông tại $B \iff b^2 = ac$. $\square$

### Thí dụ 4

*Cho các số thực dương $a, b, c$ thuộc khoảng $(0; 1)$. Chứng minh rằng*

$$a(1 - b) + b(1 - c) + c(1 - a) < 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 4">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Mỗi số hạng ở vế trái $a(1 - b), b(1 - c), c(1 - a)$ có thể xem là tích độ dài hai cạnh của một tam giác nên gợi ý đến vẽ tam giác đều $ABC$ có cạnh bằng $1$ (h. 3). Trên các cạnh $AB, BC$ và $CA$ lấy các điểm $M, N$ và $P$ sao cho $AM = a$, $BN = b$, $CP = c$. Ta có

$$2S_{AMP} + 2S_{BMN} + 2S_{CPN} < 2S_{ABC}$$

hay $a(1 - c)\sin 60^\circ + b(1 - a)\sin 60^\circ + c(1 - b)\sin 60^\circ < 1 \cdot 1 \cdot \sin 60^\circ$. Suy ra $a(1 - b) + b(1 - c) + c(1 - a) < 1$ (bằng cách đổi vai trò hoán vị giữa $a, b, c$). $\square$

### Thí dụ 5

*Cho ba số dương $x, y, z$ thỏa mãn hệ thức $xyz(x + y + z) = 4$. Tìm giá trị nhỏ nhất của biểu thức $P = (x + y)(x + z)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 5">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Từ tích $xyz(x + y + z)$ ta nghĩ đến công thức Héron tính diện tích tam giác: $S_{ABC} = \sqrt{p(p-a)(p-b)(p-c)}$ với $a, b, c$ là độ dài các cạnh của tam giác $ABC$, $p$ là nửa chu vi.

Với $x, y, z$ là các số dương nên lấy các đoạn thẳng có độ dài lần lượt là $x+y, y+z, z+x$ luôn là độ dài ba cạnh của một tam giác $ABC$ (h. 4) và $x = AM = AN, y = CN = CP, z = BM = BP$ với $M, N, P$ là các tiếp điểm của $AB, AC$ và $BC$ với đường tròn nội tiếp tam giác $ABC$.

Khi đó ta có $p = x + y + z \implies p(p-a)(p-b)(p-c) = (x+y+z)xyz = 4$. Suy ra

$$2S_{ABC} = 2\sqrt{p(p-a)(p-b)(p-c)} = AB \cdot AC \cdot \sin A \iff 4 = (x+y)(x+z)\sin A.$$

Mà $0 < \sin A \le 1$ nên $P = (x+y)(x+z) \ge 4$.

$$(x+y)(x+z) = 4 \iff \sin A = 1 \iff \widehat{A} = 90^\circ \iff (x+y)^2 + (x+z)^2 = (y+z)^2 \iff x(x+y+z) = yz.$$

Kết hợp $xyz(x+y+z) = 4$ có $yz = 2$. Chọn $y = z = \sqrt{2}$ thì $x = 2 - \sqrt{2}$. Vậy $P$ đạt giá trị nhỏ nhất bằng $4$, chẳng hạn khi $x = 2 - \sqrt{2}; \, y = z = \sqrt{2}$. $\square$

### Thí dụ 6

*Cho các số dương $a, b, c$ và $\sqrt{a} + \sqrt{b} + \sqrt{c} = \dfrac{\sqrt{3}}{2}$. Chứng minh rằng hệ phương trình sau có nghiệm duy nhất:*

$$\begin{cases} \sqrt{y - a} + \sqrt{z - a} = 1 \\ \sqrt{z - b} + \sqrt{x - b} = 1 \\ \sqrt{x - c} + \sqrt{y - c} = 1. \end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/thcs-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 6">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Xét tam giác đều $ABC$ có cạnh bằng $1$. Áp dụng kết quả sau: *"Nếu $M$ là một điểm bất kì nằm trong tam giác đều, thì tổng các khoảng cách từ $M$ xuống ba cạnh bằng chiều cao của nó."*

Vẽ đường thẳng song song với $BC$ cách $BC$ một khoảng $\sqrt{a}$ và đường thẳng song song với $AC$ cách $AC$ một khoảng $\sqrt{b}$, chúng cắt nhau tại $M$ (h. 5). Từ kết quả trên và giả thiết suy ra khoảng cách từ $M$ xuống $AB$ là $\sqrt{c}$. Từ định lí Pythagore ta nhận thấy $x = MA^2; \, y = MB^2; \, z = MC^2$ là một nghiệm của hệ đã cho. Bằng phản chứng ta có thể dễ dàng chứng minh được hệ đã cho có nghiệm duy nhất trên. $\square$

### Thí dụ 7

*Cho $a, b, c$ là các số dương thuộc khoảng $(0; 1)$ và $a^2 + b^2 + c^2 = \dfrac{3}{2}$. Tìm giá trị nhỏ nhất của biểu thức*

$$M = \frac{1}{1 - a^2} + \frac{1}{1 - b^2} + \frac{1}{1 - c^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/thcs-hinh-6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 7">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** Dựng nửa đường tròn tâm $O$, đường kính $AB = 1$ (h. 6). Do $0 < a < 1$ nên trên nửa đường tròn đó lấy điểm $M$ sao cho $AM = a$, ta có $\widehat{AMB} = 90^\circ \iff AM \perp BM$ nên $2S_{ABM} = AM \cdot BM = a\sqrt{1 - a^2}$.

Dễ thấy $2S_{ABM} \le 2S_{ABM_0}$ (với $M_0$ là điểm chính giữa của nửa đường tròn đã cho):

$$a\sqrt{1 - a^2} \le OM_0 \cdot AB = \frac{1}{2} \cdot 1 = \frac{1}{2} \iff a^2(1 - a^2) \le \frac{1}{4} \iff \frac{1}{1 - a^2} \ge 4a^2.$$

Đẳng thức xảy ra khi và chỉ khi $M \equiv M_0 \iff a^2 = \dfrac{1}{2}$. Hoàn toàn tương tự ta cũng có $\dfrac{1}{1 - b^2} \ge 4b^2$; $\dfrac{1}{1 - c^2} \ge 4c^2$. Do đó

$$M = \frac{1}{1 - a^2} + \frac{1}{1 - b^2} + \frac{1}{1 - c^2} \ge 4(a^2 + b^2 + c^2) = 4 \cdot \frac{3}{2} = 6.$$

Vậy $M$ đạt giá trị nhỏ nhất bằng $6$ khi $a^2 = b^2 = c^2 = \dfrac{1}{2} \iff a = b = c = \dfrac{\sqrt{2}}{2}$. $\square$

### Bài tập tự luyện

**Bài 1.** Cho $a > b > c > 0$. Chứng minh rằng $\sqrt{a} - \sqrt{b} < \sqrt{a - b}$.

**Bài 2.** Cho $a > c; \, b > c > 0$. Chứng minh rằng $\sqrt{c(a - c)} + \sqrt{c(b - c)} < \sqrt{ab}$.

**Bài 3.** Cho $x, y, z, t$ là các số thực dương thuộc khoảng $(0; 1)$. Chứng minh rằng $x(1 - y) + y(1 - z) + z(1 - t) + t(1 - x) < 2$.

**Bài 4.** Chứng minh rằng với mọi số thực dương $a, b, c, d$ ta luôn có $\sqrt{(a^2 + c^2)(b^2 + c^2)} + \sqrt{(a^2 + d^2)(b^2 + d^2)} \ge (a + b)(c + d)$.

**Bài 5.** Chứng minh rằng với mọi số thực dương $a, b, c$ ta luôn có $\left|\sqrt{a^2 + b^2} - \sqrt{a^2 + c^2}\right| < |b - c|$.

**Bài 6.** Cho $a, b, c$ là các số dương thuộc khoảng $(0; 1)$ và $a + b + c = \dfrac{3\sqrt{2}}{2}$. Chứng minh rằng

$$M = \frac{1}{a(1 - a^2)} + \frac{1}{b(1 - b^2)} + \frac{1}{c(1 - c^2)} \ge 6\sqrt{2}.$$
