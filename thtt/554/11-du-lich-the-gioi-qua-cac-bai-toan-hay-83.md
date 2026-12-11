---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 83 (RMO 1998) & Bài toán 85"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-83"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 554
month: 8
year: 2023
magazine_pages: "46"
lang: vi
permalink: /thtt/554/11-du-lich-the-gioi-qua-cac-bai-toan-hay-83/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Bài toán 83 (RMO 1998)
*Cho tứ giác lồi $PQRS$ nằm bên trong tam giác $ABC$ mà diện tích tam giác này là $1$. Chứng minh rằng ba trong số bốn đỉnh của tứ giác tạo thành một tam giác có diện tích bé hơn hoặc bằng $\dfrac{1}{4}$.*

**Lời giải.**

- Trước tiên ta chứng minh rằng: *Nếu $PQRS$ là hình bình hành nằm bên trong tam giác $ABC$ thì diện tích lớn nhất của nó là $\dfrac{1}{2}$ $(*)$.*

Thật vậy, giả thiết rằng hình bình hành đó có diện tích lớn nhất. Nếu hình bình hành đó có ít hơn $2$ đỉnh nằm trên các cạnh của tam giác thì ta có thể mở rộng nó cho tới khi được $2$ đỉnh nằm trên cạnh của tam giác (nếu đã có $1$ đỉnh nằm trên cạnh thì kéo dài một trong hai cạnh chứa đỉnh đó cho tới khi gặp cạnh kia của tam giác; nếu chưa có đỉnh nào thì có thể trương một trong hai đường chéo). Việc này sẽ làm tăng diện tích của hình bình hành, mâu thuẫn với giả thiết. Vì vậy, phải có ít nhất $2$ đỉnh nằm trên cạnh của tam giác.

Nếu chỉ có đúng $2$ đỉnh, ta có thể dịch cạnh chứa $2$ đỉnh đó ra một tí, khi đó hình bình hành sẽ không còn đỉnh nào nằm trên cạnh tam giác, mà diện tích không thay đổi, nghĩa là vẫn lớn nhất. Điều này mâu thuẫn với giả thiết. Như vậy phải có ít nhất $3$ đỉnh của hình bình hành nằm trên cạnh của tam giác.

Giả sử có đúng $3$ đỉnh nằm trên cạnh tam giác, chẳng hạn: $Q, R$ thuộc $BC$, $S$ thuộc $AC$, $P$ không nằm trên cạnh tam giác (xem hình 1). Ta dịch hai điểm $P, Q$ (tương ứng $S, R$) dọc theo các tia $SP, CQ$ sao cho $PQ \parallel SR$ và vẫn giữ nguyên khoảng cách giữa $PQ$ và $RS$, cho đến khi $P$ nằm trên một cạnh ($P \equiv P_1$), ta được hình bình hành $S_1 P_1 Q_1 R_1$ có diện tích bằng diện tích hình bình hành $SPQR$. Ta thấy cho tăng khoảng cách giữa hai cạnh $P_1 Q_1$ và $S_1 R_1$ thì diện tích hình bình hành $S_1 P_1 Q_1 R_1$ sẽ lớn hơn diện tích hình bình hành $SPQR$, điều này mâu thuẫn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-11-h1.svg' | relative_url }}" alt="Hình 1 — Dịch hình bình hành SPQR thành S1P1Q1R1 trong tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Vì vậy cả $4$ đỉnh của hình bình hành đều nằm trên các cạnh tam giác. Giả sử $Q, R$ thuộc $BC$, $S$ thuộc $AC$, $P$ thuộc $AB$. Lúc này ta dịch cạnh $RQ$ dọc theo $CB$ sao cho $Q \equiv B$ (xem hình 2). Điều này không làm thay đổi diện tích hình bình hành $PQRS$. Lúc đó ta có:
$$\triangle APS \sim \triangle ABC \Rightarrow \frac{S_{APS}}{S_{ABC}} = \frac{AS^2}{AC^2} \Rightarrow S_{APS} = \frac{AS^2}{AC^2}.$$
$$\triangle CRS \sim \triangle CBA \Rightarrow \frac{S_{CRS}}{S_{ABC}} = \frac{CS^2}{AC^2} \Rightarrow S_{CRS} = \frac{CS^2}{AC^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-11-h2.svg' | relative_url }}" alt="Hình 2 — Hình bình hành PQRS có Q trùng B nội tiếp trong tam giác ABC">
  <figcaption>Hình 2</figcaption>
</figure>

Do đó: $S_{PQRS}$ lớn nhất $\Leftrightarrow S_{APS} + S_{CRS}$ nhỏ nhất. Điều này nghĩa là ta cần tìm vị trí của $S$ trên $AC$ sao cho $AS^2 + CS^2$ nhỏ nhất. Ta có:
$$AS^2 + CS^2 = AS^2 + (AC - AS)^2 = 2AS^2 - 2AC \cdot AS + AC^2 = 2\left(AS - \frac{AC}{2}\right)^2 + \frac{AC^2}{2} \ge \frac{AC^2}{2}.$$
Suy ra $S$ phải là trung điểm của $AC$ và $\max S_{PQRS} = \dfrac{1}{2}$. Khẳng định $(*)$ được chứng minh.

- Bây giờ xét tứ giác lồi $PQRS$ bất kỳ như hình 3. Dễ thấy rằng tứ giác lồi này luôn chứa điểm $X$ để ba đỉnh của nó cùng với điểm $X$ tạo thành hình bình hành, chẳng hạn như hình bình hành $PQXS$. Kết hợp với $(*)$ ta có:
$$S_{PQS} = \frac{1}{2} S_{PQXS} < \frac{1}{2} S_{PQRS} \le \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4} \quad (\text{đpcm}).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-11-h3.svg' | relative_url }}" alt="Hình 3 — Tứ giác lồi PQRS chứa hình bình hành PQXS nằm trong tam giác ABC">
  <figcaption>Hình 3</figcaption>
</figure>

*Nhận xét.* Chỉ có một bạn đọc từ Long An có lời giải đúng với cách giải tương tự như trên. — *Như Hoàng*

### Bài toán 85 (Bài tập đề nghị)
*Bạn đọc gửi lời giải về Tòa soạn TH&TT trước ngày 30/9/2023.*

**Bài toán 85.** Tìm tất cả các số nguyên $n > 1$ sao cho $\dfrac{2^n + 1}{n^2}$ là một số nguyên.
*Khánh Hữu (Hà Nội)*
