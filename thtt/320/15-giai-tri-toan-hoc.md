---
layout: thtt_article
title: "Giải trí toán học: Giải đáp «Kiến bò trên bánh chưng» — Di chuyển theo tọa độ"
slug: "15-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "VKT, Vân Khanh"
issue: 320
month: "02"
year: 2004
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/320/15-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/banner-giai-tri.webp' | relative_url }}" alt="Tiêu mục Giải trí toán học">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/logo-40-nam-thtt.webp' | relative_url }}" alt="Biểu trưng kỉ niệm 40 năm Toán học và Tuổi trẻ (1964–2004)">
  <figcaption>Biểu trưng kỉ niệm 40 năm Toán học và Tuổi trẻ (1964–2004)</figcaption>
</figure>

## Giải đáp: Kiến bò trên bánh chưng

Từ điểm $T$ có thể đến $3$ đỉnh (điểm) gần nhất $P, Q, N$. Theo yêu cầu của đề bài từ mỗi điểm này chỉ có $6$ cách đi đến $M$ (hướng về $M$, ngắn nhất, không quay trở lại). Có thể tính được $6$ cách đó khi xét các đỉnh tiếp theo (lần lượt có $3$ cách rồi $2$ hoặc $1$ cách đi như con số ghi tại đỉnh đó).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/bia4-kien-bo-banh-chung.svg' | relative_url }}" alt="Sơ đồ đếm số cách đi trong bài toán Kiến bò trên bánh chưng">
  <figcaption>Số cách đi ngắn nhất từ các đỉnh tới $M$ trên mặt chiếc bánh chưng</figcaption>
</figure>

Vậy từ $T$ đến $M$ có $18$ cách đi.

*Các bạn nhận được quà của Tòa soạn:* Đặng Việt Cường (10H1 Hà Nội – Amsterdam), Lê Tuấn (10B2, THPT Sơn Tây, Hà Tây), Phan Long Thành (12E, THPT Trần Nhật Duật, Yên Bái), Vũ Văn Dũng (K28E Toán, ĐHSP Hà Nội 2, Vĩnh Phúc).

*VKT*

---

## Di chuyển theo tọa độ

Hình dưới biểu thị một tháp khổng lồ đang xây dựng hình chóp cụt đáy vuông nhìn ở phía trong từ dưới lên trên, bốn cạnh nằm về bốn hướng: Đông, Tây, Nam, Bắc. Tháp có nhiều tầng, các quả cầu rỗng bằng nhau thì cùng tầng. Một người cầm la-bàn di chuyển theo đường ống nối giữa các quả cầu từ quả cầu $A$ ở phía Bắc đến quả cầu $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/bia4-thap-toa-do.webp' | relative_url }}" alt="Hình minh họa bài toán Di chuyển theo tọa độ">
  <figcaption>Sơ đồ tháp hình chóp cụt với quả cầu $A$ ở phía Bắc và quả cầu $B$ ở phía Nam</figcaption>
</figure>

Bạn hãy soạn lệnh là dãy $(x, y)$ biểu thị tọa độ cần di chuyển đến, trong đó $x$ chỉ hướng (*Đông, Tây, Nam, Bắc, Đông Bắc, Tây Bắc, Đông Nam, Tây Nam, Thẳng*) (*Thẳng* là không chuyển hướng), còn $y$ chỉ *Lên* hay *Xuống* tầng (*Lên, Xuống*) để hướng dẫn người đó đi được từ $A$ đến $B$.

*Vân Khanh*
