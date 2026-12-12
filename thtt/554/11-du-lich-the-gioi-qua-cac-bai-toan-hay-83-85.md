---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay – Giải bài toán 83 & Đề bài toán 85"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-83-85"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu"
issue: 554
month: 8
year: 2023
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/554/11-du-lich-the-gioi-qua-cac-bai-toan-hay-83-85/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 83 (RMO 1998)

**Đề bài.** Cho tứ giác lồi $PQRS$ nằm bên trong tam giác $ABC$ mà diện tích tam giác này là $1$. Chứng minh rằng ba trong số bốn đỉnh của tứ giác tạo thành một tam giác có diện tích bé hơn hoặc bằng $\dfrac{1}{4}$.

**Lời giải.**

- **Bước 1:** Trước tiên ta chứng minh rằng: *Nếu $PQRS$ là hình bình hành nằm bên trong tam giác $ABC$ thì diện tích lớn nhất của nó là $\dfrac{1}{2}$* $(*)$.

  Thật vậy, giả thiết rằng hình bình hành $PQRS$ có diện tích lớn nhất. Nếu hình bình hành đó có ít hơn $2$ đỉnh nằm trên các cạnh của tam giác thì ta có thể mở rộng nó cho tới khi được $2$ đỉnh nằm trên cạnh của tam giác (nếu đã có $1$ đỉnh nằm trên cạnh thì kéo dài một trong hai cạnh chứa đỉnh đó cho tới khi gặp cạnh kia của tam giác; nếu chưa có đỉnh nào thì có thể trương một trong hai đường chéo), làm tăng diện tích hình bình hành, mâu thuẫn. Nếu chỉ có đúng $2$ đỉnh, ta có thể dịch cạnh chứa $2$ đỉnh đó ra một ít để hình bình hành không còn đỉnh nào nằm trên cạnh mà diện tích không đổi (vẫn lớn nhất), lại mâu thuẫn. Vậy phải có ít nhất $3$ đỉnh nằm trên cạnh tam giác.

  Giả sử có đúng $3$ đỉnh nằm trên cạnh tam giác, chẳng hạn $Q, R \in BC,\; S \in AC$, còn $P$ không nằm trên cạnh tam giác. Ta dịch hai điểm $P, Q$ (tương ứng $S, R$) dọc theo các tia $SP, CQ$ sao cho $PQ \parallel SR$ và giữ nguyên khoảng cách giữa $PQ$ và $RS$, đến khi $P$ nằm trên một cạnh ($P \equiv P_1$), thu được hình bình hành $S_1 P_1 Q_1 R_1$ có cùng diện tích với $SPQR$. Khi đó tăng khoảng cách giữa hai cạnh $P_1 Q_1$ và $S_1 R_1$ sẽ làm diện tích $S_1 P_1 Q_1 R_1$ lớn hơn diện tích $SPQR$, mâu thuẫn.

  <figure class="thtt-fig">
    <img src="{{ '/public/thtt/554/figures/fig-11-1.svg' | relative_url }}" alt="Ba hình vẽ minh họa chứng minh Bài toán 83 (RMO 1998)">
    <figcaption>Minh họa phép dịch chuyển hình bình hành và điểm $X$ bên trong tứ giác lồi $PQRS$.</figcaption>
  </figure>

  Vì vậy cả $4$ đỉnh của hình bình hành đều nằm trên các cạnh tam giác. Giả sử $Q, R \in BC,\; S \in AC,\; P \in AB$. Dịch cạnh $RQ$ dọc theo $CB$ sao cho $Q \equiv B$ (không làm thay đổi diện tích hình bình hành $PQRS$). Lúc đó:

  $$
  \triangle APS \sim \triangle ABC \implies S_{APS} = \dfrac{AS^2}{AC^2}, \qquad \triangle CRS \sim \triangle CBA \implies S_{CRS} = \dfrac{CS^2}{AC^2}.
  $$

  Do đó $S_{PQRS} = 1 - S_{APS} - S_{CRS}$ lớn nhất $\iff S_{APS} + S_{CRS}$ nhỏ nhất $\iff AS^2 + CS^2$ nhỏ nhất. Ta có:

  $$
  AS^2 + CS^2 = AS^2 + (AC - AS)^2 = 2\left(AS - \dfrac{AC}{2}\right)^2 + \dfrac{AC^2}{2} \ge \dfrac{AC^2}{2}.
  $$

  Suy ra $S$ là trung điểm của $AC$ và $\max S_{PQRS} = 1 - \dfrac{1}{2} = \dfrac{1}{2}$. Khẳng định $(*)$ được chứng minh.

- **Bước 2:** Bây giờ xét tứ giác lồi $PQRS$ bất kỳ nằm trong tam giác $ABC$. Dễ thấy rằng tứ giác lồi này luôn chứa một điểm $X$ để ba đỉnh của nó cùng với điểm $X$ tạo thành hình bình hành, chẳng hạn hình bình hành $PQXS$. Kết hợp với $(*)$ ta có:

  $$
  S_{PQS} = \dfrac{1}{2} S_{PQXS} < \dfrac{1}{2} S_{PQRS} \le \dfrac{1}{2} \cdot \dfrac{1}{2} = \dfrac{1}{4} \quad (\text{đpcm}).
  $$

*Nhận xét:* Chỉ có bạn Nguyễn Văn Cảnh (GV THCS Long Hậu, Cần Giuộc, Long An) có lời giải đúng với cách giải tương tự như trên. Xin hoan nghênh bạn.

*Như Hoàng*

## Đề Bài toán 85

Sau đây là bài tập đề nghị. Bạn đọc gửi lời giải về Tòa soạn Tạp chí TH&TT trước ngày 30/9/2023.

**BÀI TOÁN 85.** Tìm tất cả các số nguyên $n > 1$ sao cho $\dfrac{2^n + 1}{n^2}$ là một số nguyên.

*Khánh Hữu (Hà Nội)*
