---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 518 & Lời giải có đúng không?"
slug: "13-sai-lam-o-dau-518"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 522
month: 12
year: 2020
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/522/13-sai-lam-o-dau-518/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/sec-slod.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Sai ở đâu!

*(Đề đăng trên TH&TT số 518, tháng 8 năm 2020)*

**Phân tích.** Ta cần lưu ý rằng, để sử dụng BĐT Cauchy ta quan tâm tới hai điều: thứ nhất là chọn được *"điểm rơi"* (giá trị xảy ra dấu "$=$") của bài toán nằm trong tập xác định cần xét, thứ hai chọn các số hạng trong biểu thức để đánh giá sao cho biểu thức cần xét đạt được GTLN (GTNN) tại điểm rơi. Trong lời giải, bạn An đã mắc sai lầm ở hai điều đã chỉ ra này, cụ thể: bạn An đã chọn hai số hạng là $x$ và $\dfrac{4}{x}$ là không phù hợp vì khi áp dụng BĐT Cauchy thì dấu "$=$" xảy ra khi $x = 2 \notin [3; +\infty)$.

**Lời giải đúng.** Ta có: $f(x) = \dfrac{x}{x^2 + 4} = \dfrac{1}{x + \dfrac{4}{x}}$ (do $x \ge 3$).

Sử dụng giả thiết $x \ge 3$ và áp dụng BĐT Cauchy cho hai số dương, ta có:
$$x + \frac{4}{x} = \frac{4x}{9} + \frac{4}{x} + \frac{5x}{9} \ge 2\sqrt{\frac{4x}{9} \cdot \frac{4}{x}} + \frac{5 \cdot 3}{9} = \frac{13}{3}.$$
Do đó: $\dfrac{x}{x^2 + 4} = \dfrac{1}{x + \dfrac{4}{x}} \le \dfrac{3}{13}$.

Dấu "$=$" xảy ra $\Leftrightarrow x = 3$. Vậy $\max_{x \ge 3} f(x) = \dfrac{3}{13}$.

*Chú ý:* Có thể dùng công cụ đạo hàm để tìm GTLN của $f(x)$ như sau: $f'(x) = \dfrac{-x^2 + 4}{(x^2 + 4)^2} < 0, \ \forall x \ge 3 \Rightarrow$ hàm số nghịch biến trên $[3; +\infty)$, do đó $f(x) \le f(3) = \dfrac{3}{13} \Rightarrow \max_{x \ge 3} f(x) = \dfrac{3}{13}$.

*Nhận xét.* Tuyên dương ba bạn đã phát hiện được sai lầm và đưa ra lời giải đúng, đó là các bạn: Lê Ngô Nhật Huy (Bến Tre), Nguyễn Anh Thư (Sóc Trăng), Lê Thị Thanh Tâm (Thừa Thiên Huế).  
**KIHIVI**

---

### Lời giải có đúng không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/illus-slod-boy.webp' | relative_url }}" alt="Minh họa chuyên mục Lời giải có đúng không?">
</figure>

Trong bài kiểm tra môn Hình học lớp 11 có câu hỏi sau đây:

*Cho tứ diện $ABCD$ có $AC = a$, $BD = 3a$. Gọi $M$ và $N$ lần lượt là trung điểm của $AD$ và $BC$. Biết góc giữa hai đường thẳng $AC$ và $DB$ là $60^\circ$. Tính $MN$.*

**Sau đây là phần lập luận và đáp án của bạn Minh Quân:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-13-tu-dien.svg' | relative_url }}" alt="Hình vẽ tứ diện ABCD với M, N là trung điểm AD và BC">
</figure>

Ta có: $\overrightarrow{MN} = \overrightarrow{MA} + \overrightarrow{AC} + \overrightarrow{CN}$ và $\overrightarrow{MN} = \overrightarrow{MD} + \overrightarrow{DB} + \overrightarrow{BN}$ nên
$$2\overrightarrow{MN} = \overrightarrow{MA} + \overrightarrow{MD} + \overrightarrow{AC} + \overrightarrow{DB} + \overrightarrow{CN} + \overrightarrow{BN} = \overrightarrow{AC} + \overrightarrow{DB}.$$
Do đó:
$$4MN^2 = AC^2 + DB^2 + 2\overrightarrow{AC}\cdot\overrightarrow{DB} = a^2 + 9a^2 + 2 \cdot a \cdot 3a \cdot \cos 60^\circ = 13a^2.$$
Vậy $MN = \dfrac{a\sqrt{13}}{2}$.

*Theo các bạn, bạn Minh Quân có được điểm tối đa của câu hỏi này không?*

**NGUYỄN VĂN XÁ** *(GV THPT Yên Phong số 2, Bắc Ninh)*
