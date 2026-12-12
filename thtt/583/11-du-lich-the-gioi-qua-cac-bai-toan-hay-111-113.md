---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 111 – Đề bài toán 113)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-111-113"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng (Hà Nội)"
issue: 583
month: 1
year: 2026
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/583/du-lich-the-gioi-qua-cac-bai-toan-hay-111-113/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 111 (IMO 1992)

**Bài toán 111.** *$$(L)$$ là tiếp tuyến của đường tròn $$(C)$$ và $$M$$ là điểm trên $$(L)$$. Hãy tìm quỹ tích các điểm $$P$$ thỏa mãn tính chất: tồn tại hai điểm $$R, Q$$ trên $$(L)$$ sao cho $$RM = QM$$ và tam giác $$PQR$$ nhận $$(C)$$ là đường tròn nội tiếp.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art11-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán 111 (IMO 1992)">
</figure>

Gọi $$X$$ là tiếp điểm của $$(L)$$ và $$(C)$$, $$O$$ là tâm của $$(C)$$. Giả sử $$XO$$ cắt $$(C)$$ tại điểm thứ hai $$Z$$. Gọi $$Y$$ là điểm trên $$QR$$ sao cho $$M$$ là trung điểm của $$XY$$. Gọi $$(C')$$ là đường tròn bàng tiếp góc $$P$$ của tam giác $$PQR$$ (tâm $$O'$$) và tiếp xúc với $$QR$$ tại $$Y'$$.

Phép vị tự tâm $$P$$, tỉ số $$\dfrac{PY'}{PZ}$$ biến $$(C)$$ thành $$(C')$$, tiếp tuyến với $$(C)$$ tại $$Z$$ biến thành đường thẳng $$QR$$, suy ra $$Z$$ biến thành $$Y'$$. Ta chứng minh $$QX = RY'$$.

Thật vậy, $$X, Y'$$ là chân các đường vuông góc hạ từ $$O, O'$$ xuống $$QR$$, và $$\widehat{OQO'} = \widehat{ORO'} = 90^\circ$$. Suy ra $$\triangle QY'O' \sim \triangle OXQ$$ nên $$\dfrac{QY'}{Y'O'} = \dfrac{OX}{XQ}$$, và $$\triangle RXO \sim \triangle O'Y'R$$ nên $$\dfrac{RX}{XO} = \dfrac{O'Y'}{Y'R}$$. Nhân vế theo vế suy ra $$QY' \cdot XQ = Y'O' \cdot OX = RX \cdot Y'R$$, từ đó:

$$\frac{QX}{RX} = \frac{RY'}{QY'} \Leftrightarrow \frac{QX}{RX + QX} = \frac{RY'}{QY' + RY'} \Leftrightarrow \frac{QX}{QR} = \frac{RY'}{QR} \Rightarrow QX = RY'.$$

Mặt khác $$QX = RY$$ vì $$M$$ là trung điểm chung của $$XY$$ và $$QR$$, do đó $$Y \equiv Y'$$. Như vậy $$P$$ luôn nằm trên tia $$YZ$$ cố định (nằm khác phía với $$Y$$ so với $$Z$$, tức tia đối của tia $$ZY$$ kể từ $$Z$$ — trong bài in là tia $$YZ$$).

Đảo lại, lấy điểm $$P$$ bất kỳ trên tia $$YZ$$ (phần kéo dài qua $$Z$$) thì lập luận tương tự cho $$QX = RY$$, kết hợp $$M$$ là trung điểm $$XY$$ suy ra $$M$$ là trung điểm $$QR$$. Vậy quỹ tích của $$P$$ là tia $$YZ$$ (phần ngoài đoạn $$YZ$$ phía $$Z$$).

*Nhận xét: Hoan nghênh bạn Vũ Đức Duy (phường Bình Lợi Trung, TP. Hồ Chí Minh) đã có lời giải đúng.*

## Đề bài toán 113

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30/1/2026.*

**Bài toán 113.** Cho hệ phương trình với $$x_1, x_2, \ldots, x_n$$ là các ẩn số:

$$\begin{cases}
a x_1^2 + b x_1 + c = x_2 \\
a x_2^2 + b x_2 + c = x_3 \\
\cdots \\
a x_{n-1}^2 + b x_{n-1} + c = x_n \\
a x_n^2 + b x_n + c = x_1,
\end{cases}$$

trong đó $$a, b, c$$ là các số thực và $$a \ne 0$$. Chứng minh rằng:
- a) hệ không có nghiệm thực nếu $$(b - 1)^2 - 4ac < 0$$;
- b) hệ có một nghiệm duy nhất nếu $$(b - 1)^2 - 4ac = 0$$;
- c) hệ có hơn một nghiệm thực nếu $$(b - 1)^2 - 4ac > 0$$.
