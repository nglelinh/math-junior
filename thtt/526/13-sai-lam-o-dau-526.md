---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp số 522 & Đề mới: Đáp án nào?)"
slug: "13-sai-lam-o-dau-526"
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Anh Vũ"
issue: 526
month: 4
year: 2021
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/526/13-sai-lam-o-dau-526/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/526/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải có đúng không? *(Đề đăng trên TH&TT số 522, tháng 12 năm 2020)*

### Phân tích

Hai vectơ $\overrightarrow{AC}, \overrightarrow{DB}$ lần lượt là vectơ chỉ phương của các đường thẳng $AC, DB$. Nếu góc giữa $\overrightarrow{AC}$ và $\overrightarrow{DB}$ là $\alpha$ với $0^\circ \le \alpha \le 90^\circ$ thì góc giữa hai đường thẳng $AC, DB$ bằng $\alpha$. Nếu góc giữa $\overrightarrow{AC}$ và $\overrightarrow{DB}$ là $\alpha$ với $90^\circ < \alpha \le 180^\circ$ thì góc giữa hai đường thẳng $AC, DB$ bằng $180^\circ - \alpha$. Vì thế, khi góc giữa hai đường thẳng $AC, DB$ bằng $60^\circ$ thì hoặc $\left(\overrightarrow{AC}, \overrightarrow{DB}\right) = 60^\circ$, hoặc $\left(\overrightarrow{AC}, \overrightarrow{DB}\right) = 120^\circ$. Lời giải của bạn Minh Quân chỉ xét trường hợp thứ nhất mà bỏ sót trường hợp thứ hai nên chưa đạt điểm tối đa.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-13-1.svg' | relative_url }}" alt="Hình tứ diện ABCD với trung điểm M, N">
  <figcaption>Hình tứ diện $ABCD$ và đoạn nối trung điểm $MN$.</figcaption>
</figure>

### Lời giải đúng

Ta có $\overrightarrow{MN} = \overrightarrow{MA} + \overrightarrow{AC} + \overrightarrow{CN}$ và $\overrightarrow{MN} = \overrightarrow{MD} + \overrightarrow{DB} + \overrightarrow{BN}$, nên:
$$2\overrightarrow{MN} = \overrightarrow{MA} + \overrightarrow{MD} + \overrightarrow{AC} + \overrightarrow{DB} + \overrightarrow{CN} + \overrightarrow{BN} = \overrightarrow{AC} + \overrightarrow{DB}.$$
Bình phương hai vế:
$$4MN^2 = AC^2 + DB^2 + 2\overrightarrow{AC}\cdot\overrightarrow{DB} = a^2 + 9a^2 + 2\cdot a\cdot 3a\cdot \cos\left(\overrightarrow{AC}, \overrightarrow{DB}\right).$$
- Nếu $\left(\overrightarrow{AC}, \overrightarrow{DB}\right) = 60^\circ$ thì $4MN^2 = 10a^2 + 6a^2\cdot\dfrac{1}{2} = 13a^2 \Rightarrow MN = \dfrac{a\sqrt{13}}{2}$.
- Nếu $\left(\overrightarrow{AC}, \overrightarrow{DB}\right) = 120^\circ$ thì $4MN^2 = 10a^2 + 6a^2\left(-\dfrac{1}{2}\right) = 7a^2 \Rightarrow MN = \dfrac{a\sqrt{7}}{2}$.

Vậy $MN = \dfrac{a\sqrt{7}}{2}$ hoặc $MN = \dfrac{a\sqrt{13}}{2}$.

*Nhận xét (Kihivi):* Các bạn tham gia bài này đã không phát hiện ra sai lầm; cần nhớ rằng góc giữa hai vectơ $\overrightarrow{AC}$ và $\overrightarrow{DB}$ có thể là góc tù.

---

## Đề mới: Đáp án nào?

Trong giờ bài tập về số phức ở lớp 12 Văn, thầy giáo cho bài tập trắc nghiệm sau:

> Cho hai số phức $z_1, z_2$ thỏa mãn $|z_1 + 1 - i| = 1$ và $z_2 = iz_1$. Tìm giá trị lớn nhất của biểu thức $P = |z_1 - z_2|$.
>
> **A.** $P = \sqrt{2} + 2$ &emsp; **B.** $P = 2\sqrt{2} + 2$ &emsp; **C.** $P = 2\sqrt{2}$ &emsp; **D.** $P = 4$.

Bạn Thành Trung lên bảng trình bày lời giải như sau:

*Lời giải của Thành Trung:* Sử dụng kết quả: cho hai đường tròn $(C)$ tâm $I$ bán kính $R$ và $(C')$ tâm $I'$ bán kính $R'$; với $A \in (C)$ và $B \in (C')$, độ dài $AB$ lớn nhất bằng $II' + R + R'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-13-2.svg' | relative_url }}" alt="Hai đường tròn (C) và (C') cắt nhau">
  <figcaption>Minh họa hai đường tròn $(C)$ tâm $I$ và $(C')$ tâm $I'$ trong lời giải của bạn Thành Trung.</figcaption>
</figure>

Gọi $z_1 = x + yi\ (x, y \in \mathbb{R})$ có điểm biểu diễn $A(x; y)$, khi đó $z_2 = iz_1 = -y + xi$ có điểm biểu diễn $B(-y; x)$.
- Từ $|z_1 + 1 - i| = 1 \Leftrightarrow (x + 1)^2 + (y - 1)^2 = 1$, suy ra $A \in (C)$ tâm $I(-1; 1)$, bán kính $R = 1$.
- Từ $|z_1 + 1 - i| = 1 \Leftrightarrow \left|\dfrac{z_2}{i} + 1 - i\right| = 1 \Leftrightarrow |z_2 + 1 + i| = 1 \Leftrightarrow (-y + 1)^2 + (x + 1)^2 = 1$, suy ra $B \in (C')$ tâm $I'(-1; -1)$, bán kính $R' = 1$.

Do đó $P = |z_1 - z_2| = AB$ đạt giá trị lớn nhất bằng $II' + R + R' = 2 + 1 + 1 = 4$. Chọn **D**.

Cả lớp xem xét kĩ và đều đồng ý đúng, nhưng thầy giáo khẳng định lời giải trên chưa đúng. Các bạn hãy chỉ ra chỗ sai của bạn Thành Trung giúp lớp 12 Văn nhé!

*— Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Hoài Nhơn, Bình Định).*
