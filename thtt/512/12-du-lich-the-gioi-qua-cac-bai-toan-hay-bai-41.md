---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay – Bài 41 & Giải đáp đố vui 64 = 65?"
slug: 12-du-lich-the-gioi-qua-cac-bai-toan-hay-bai-41
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng (Hà Nội)"
issue: 512
month: "02"
year: 2020
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/512/12-du-lich-the-gioi-qua-cac-bai-toan-hay-bai-41/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/512/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Lời giải Bài 41 (Mathematical Excalibur, vol. 10, No 3)

*(Đề nghị ở TH&TT số 510, T12.2019).*

**Bài 41.** *Với mọi số nguyên $n \ge 6$, chứng minh rằng:*

$$\sum_{k=1}^{n-1} \frac{n}{n - k} \cdot \frac{1}{2^{k-1}} \le \frac{16}{5} \quad (1).$$

**Lời giải.** Ta chứng minh (1) bằng quy nạp. Đặt $a_n = \displaystyle\sum_{k=1}^{n-1} \frac{n}{n - k} \cdot \frac{1}{2^{k-1}}$.

Với $n = 6$ ta có $a_6 = \displaystyle\sum_{k=1}^{5} \frac{6}{6 - k} \cdot \frac{1}{2^{k-1}} = \frac{16}{5}$.

Giả sử rằng (1) đúng với $n \ge 6$, tức là $a_n \le \dfrac{16}{5}$. Ta có:

$$a_{n+1} = \sum_{k=1}^{n} \frac{n + 1}{n + 1 - k} \cdot \frac{1}{2^{k-1}} = \sum_{j=0}^{n-1} \frac{n + 1}{n - j} \cdot \frac{1}{2^j} = \frac{n + 1}{n} + \sum_{j=1}^{n-1} \frac{n + 1}{n - j} \cdot \frac{1}{2^j} = \frac{n + 1}{n}\left(1 + \frac{a_n}{2}\right) \le \frac{7}{6}\left(1 + \frac{8}{5}\right) < \frac{16}{5}.$$

Vậy (1) đúng với $n + 1$. Theo nguyên lý quy nạp, BĐT (1) được chứng minh với mọi số nguyên $n \ge 6$. *(Nhận xét: Rất tiếc là không có bạn nào giải được bài này — Như Hoàng, Hà Nội).*

### Bài tập đề nghị: Bài 43

*Bạn đọc gửi lời giải về Tòa soạn TH&TT trước ngày 31.3.2020:*

**Bài 43.** *Gọi $R, r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp tam giác $ABC$. Chứng minh rằng:*

$$\frac{\cos A}{\sin^2 A} + \frac{\cos B}{\sin^2 B} + \frac{\cos C}{\sin^2 C} \ge \frac{R}{r}.$$

---

## Giải đáp Đố vui T6.2019 – Lạ quá nhỉ: $64 = 65$?

**Đề bài.** *Cho hình vuông a) với kích thước $8 \times 8$. Chia hình vuông đó thành 2 tam giác vuông và 2 hình thang vuông như hình b). Ghép các tam giác vuông và hình thang vuông này lại ta được hình chữ nhật c). Hình vuông ban đầu có diện tích $8 \times 8 = 64$. Hình chữ nhật c) có diện tích $5 \times 13 = 65$. Như vậy $64 = 65$! Bạn cho biết lập luận trên sai từ đâu nhé?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-23-do-vui-64-65.svg' | relative_url }}" alt="Nghịch lý cắt ghép hình vuông 8x8 thành hình chữ nhật 5x13">
<figcaption>Hình minh họa nghịch lý 64 = 65.</figcaption>
</figure>

**Lời giải.** Nghịch lý này được giải thích dựa vào hệ số góc của đường thẳng. Ở hình c), hai tam giác vuông có hai cạnh là $3$ và $8$ cho cạnh huyền có hệ số góc là $-\dfrac{3}{8} = -0{,}375$. Cạnh chéo của hai hình thang vuông có hệ số góc là $-\dfrac{2}{5} = -0{,}4$. Vì $-0{,}375$ và $-0{,}4$ rất gần nhau nên mắt thường dễ tưởng chúng trùng nhau, nhưng thực tế chúng tạo thành một hình bình hành hẹp dọc theo đường chéo có diện tích đúng bằng $1$ đơn vị vuông!

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-24-do-vui-64-65-giai-thich.svg' | relative_url }}" alt="Khe hở hình bình hành diện tích 1 đơn vị giải thích nghịch lý 64 = 65">
<figcaption>Hình bình hành khe hở có diện tích đúng bằng 1 đơn vị vuông.</figcaption>
</figure>
