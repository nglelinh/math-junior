---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 64 & Đề bài toán 66"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-64"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 535
month: 1
year: 2022
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/535/12-du-lich-the-gioi-qua-cac-bai-toan-hay-64/
---

<figure class="thtt-fig thtt-sec">
  <img src="{{ '/public/thtt/535/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

**Bài toán 64 (IMO, 1981).** *Cho $P$ là điểm nằm trong tam giác $ABC$ và $D, E, F$ theo thứ tự là hình chiếu vuông góc của $P$ trên $BC, CA, AB$. Tìm tất cả các điểm $P$ sao cho tổng $\dfrac{BC}{PD} + \dfrac{CA}{PE} + \dfrac{AB}{PF}$ nhỏ nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-12-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 64: Tam giác ABC và hình chiếu D, E, F của điểm P lên các cạnh">
</figure>

Kí hiệu $AB = c,\, BC = a,\, CA = b$ và $PF = x,\, PE = y,\, PD = z$. Do $P$ nằm trong tam giác $ABC$ nên
$$S_{ABC} = S_{APB} + S_{BPC} + S_{CPA} \Rightarrow cx + by + az = 2S_{ABC} \quad (*).$$

Đặt $f(P) = \dfrac{BC}{PD} + \dfrac{CA}{PE} + \dfrac{AB}{PF} = \dfrac{a}{z} + \dfrac{b}{y} + \dfrac{c}{x}$. Ta có:
$$f(P) \cdot 2S_{ABC} = \left(\frac{a}{z} + \frac{b}{y} + \frac{c}{x}\right)(cx + by + az) = a^2 + b^2 + c^2 + cb\left(\frac{y}{x} + \frac{x}{y}\right) + ac\left(\frac{x}{z} + \frac{z}{x}\right) + ab\left(\frac{y}{z} + \frac{z}{y}\right).$$

Do $x, y, z$ dương nên theo BĐT Cauchy, ta có:
$$\frac{y}{x} + \frac{x}{y} \ge 2\sqrt{\frac{y}{x}\cdot\frac{x}{y}} = 2;\qquad \frac{x}{z} + \frac{z}{x} \ge 2\sqrt{\frac{x}{z}\cdot\frac{z}{x}} = 2;\qquad \frac{y}{z} + \frac{z}{y} \ge 2\sqrt{\frac{y}{z}\cdot\frac{z}{y}} = 2.$$

Do đó: $f(P) \cdot 2S_{ABC} \ge a^2 + b^2 + c^2 + 2cb + 2ac + 2ab = (a + b + c)^2 \Rightarrow f(P) \ge \dfrac{(a + b + c)^2}{2S_{ABC}}$.

Vậy $\min f(P) = \min\left(\dfrac{BC}{PD} + \dfrac{CA}{PE} + \dfrac{AB}{PF}\right) = \dfrac{(a + b + c)^2}{2S_{ABC}} \Leftrightarrow x = y = z \Leftrightarrow P$ là tâm đường tròn nội tiếp tam giác $ABC$.

*Nhận xét.* 1) Có thể giải bài này theo hướng: Tìm cực tiểu của hàm ba biến $f(x, y, z) = \dfrac{a}{z} + \dfrac{b}{y} + \dfrac{c}{x}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-12-2.svg' | relative_url }}" alt="Hình vẽ Nhận xét Bài toán 64: Giới hạn điểm P trên đoạn MN song song với BC">
</figure>

Ta giới hạn vị trí của điểm $P$ trên đoạn $MN$ song song với cạnh $BC$ thì các giá trị $az$ và $\dfrac{a}{z}$ không đổi với mọi điểm $P$ trên đoạn này. Bài toán đưa về tìm cực tiểu của hàm hai biến $f(x, y) = \dfrac{b}{y} + \dfrac{c}{x}$. Nhưng hai biến $x, y$ này lại liên hệ với nhau bởi điều kiện $(*)$ có dạng $cx + by = D$ với $D = 2S_{ABC} - az$ không đổi nên bài toán đưa về tìm cực trị của hàm $f(x) = \dfrac{c}{x} + \dfrac{b}{y} = \dfrac{c}{x} + \dfrac{b^2}{D - cx}$. Khảo sát hàm này ta suy ra $f$ min khi $x = y$ hay $P \equiv P_0$ là giao của $MN$ và đường phân giác $AK$ của góc $A$. Lập luận tương tự ta suy ra điểm $P$ cần tìm chính là tâm đường tròn nội tiếp tam giác $ABC$.

2) Các bạn ở Hưng Yên, Phú Thọ, Thừa Thiên Huế, Bình Định, Quảng Ngãi có lời giải ngắn gọn.

*Như Hoàng*

## Bài tập đề nghị

Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 28.2.2022.

**Bài toán 66.** *Giả sử $f(n)$ là hàm số xác định trên tập hợp số tự nhiên và lấy giá trị trong tập hợp đó. Chứng minh rằng nếu với mỗi $n$ mà có bất đẳng thức $f(n + 1) > f(f(n))$ thì với mỗi $n$ sẽ có đẳng thức $f(n) = n$.*

*Khánh Hữu (Hà Nội)*
