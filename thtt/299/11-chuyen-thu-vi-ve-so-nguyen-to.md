---
layout: thtt_article
title: "Chuyện thú vị về số nguyên tố"
slug: "11-chuyen-thu-vi-ve-so-nguyen-to"
section: "Bạn có biết?"
author: "Phan Thanh Quang (Tp. Hồ Chí Minh)"
issue: 299
month: "05"
year: 2002
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/299/11-chuyen-thu-vi-ve-so-nguyen-to/
---

Có thể nói kho tàng số nguyên tố là một nguồn cảm hứng vô tận cho những người làm toán. Người ta đã biết rất nhiều về số nguyên tố, nhưng cũng có thể nói người ta chưa biết mấy về số nguyên tố, vì vẫn còn vô hạn điều bí ẩn về số nguyên tố đang chờ "ánh sáng cuối đường hầm".

Định nghĩa về số nguyên tố quá đơn giản: số nguyên tố là số tự nhiên lớn hơn $1$ chỉ có hai ước số là $1$ và chính nó.

Xung quanh số nguyên tố có nhiều tìm tòi nho nhỏ từ nghiêm túc đến buồn cười. Sau đây là vài sự kiện thú vị.

## Số nguyên tố và bàn cờ

Bài toán này do G. L. Honaker đưa ra năm 1998. Ý tưởng là cho quân mã đi trên bàn cờ $n \times n$ ô vuông sao cho nó đi liên tiếp qua mọi ô vuông, mỗi ô chỉ $1$ lần. Đánh số thứ tự bước đi của nó với vị trí đầu tiên là số $1$. Sau đó phải đặt quân hậu ở đâu để nó có thể "bắt" tối đa các quân ở vị trí số nguyên tố. Trường hợp quân hậu bắt được tất cả các quân ở số nguyên tố thì gọi là "cú đánh hoàn hảo".

Trường hợp bàn cờ $5 \times 5$ ô được minh họa như sau: Khi quân mã đi như ở hình bên phải, đặt quân hậu ở ô $25$ chính giữa sẽ có cú đánh hoàn hảo.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/figures/ban-co-5x5.svg' | relative_url }}" alt="Bàn cờ 5x5 với đường đi quân mã và cú đánh hoàn hảo của quân hậu">
  <figcaption>Minh họa đường đi quân mã và cú đánh hoàn hảo trên bàn cờ $5 \times 5$</figcaption>
</figure>

Bài toán đặt ra là: $n$ bằng bao nhiêu để có thể tìm được một đường đi của con mã, sao cho có một cú đánh hoàn hảo?

Bài toán tổng quát *chưa có lời giải*, nhưng người ta biết rằng:
- Với $n < 5$ và $n \ge 11$ thì không có cú đánh hoàn hảo.
- Với $n = 5, 6, 7, 8$ thì có cú đánh hoàn hảo.
- Với $n = 9$ hoặc $n = 10$ thì chưa ai đưa ra kết luận.

Với $n = 8$ thì lời giải như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/figures/ban-co-8x8.svg' | relative_url }}" alt="Lời giải bài toán quân mã và số nguyên tố trên bàn cờ 8x8">
  <figcaption>Lời giải cho bàn cờ $8 \times 8$ (các ô tô màu là vị trí số nguyên tố)</figcaption>
</figure>

## Số nguyên tố và vẽ bằng một nét

Có thể dùng phương pháp hình học để xác định xem $n$ có phải là số nguyên tố hay không (trên thực tế chỉ áp dụng cho $n$ là số tương đối nhỏ).

Từ một đỉnh nào đó của đa giác đều $n$ đỉnh, đánh số $1, 2, 3, \ldots, n$ vào các đỉnh theo chiều kim đồng hồ. Nối bằng đoạn thẳng đỉnh $m$ ($m = 1, 2, \ldots, n$) với đỉnh $m + k \pmod n$ với số $k$ xác định ($1 \le k \le n - 1$) ta được những ngôi sao đều, chẳng hạn như hình dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/figures/ngoi-sao-deu.svg' | relative_url }}" alt="Các ngôi sao đều ứng với n = 7 và n = 9">
  <figcaption>Các ngôi sao đều với $n = 7$ và $n = 9$</figcaption>
</figure>

Nếu tất cả các ngôi sao $n$ đỉnh đều vẽ được bằng một nét (nghĩa là không phải nhấc đầu bút lên mà điểm đầu trùng với điểm cuối) thì $n$ là số nguyên tố. Nếu ít nhất $1$ ngôi sao $n$ đỉnh không vẽ được bằng một nét (có ngôi sao vẽ bằng một nét có ít hơn $n$ đỉnh) thì $n$ không phải là số nguyên tố.

Bài toán đặt ra là nếu $n$ không phải là số nguyên tố thì ngôi sao đều $n$ nhánh nào mà khi nối cách $k - 1$ điểm không thể vẽ bằng một nét. Câu trả lời: Không thể vẽ bằng một nét nếu $n$ và $k$ có ước chung khác $1$.

Ví dụ với $n = 15$, thì những ngôi sao đều $n$ đỉnh vẽ được bằng một nét với $k = 1, 2, 4, 7, 8, 11, 13, 14$ và không vẽ được bằng một nét với $k = 3, 5, 6, 9, 10, 12$.

Liên quan đến vấn đề này, bạn có thể xem thêm bài *Hình sao Poinsot* ở THTT số 267 (9/1999).

## Số xuôi ngược. Số quay vòng. Số toàn đơn. Số đa nguyên tố

- **Số xuôi ngược (số XN)** là số viết xuôi (từ trái sang phải) và ngược như nhau. Ví dụ: $1234554321$. Nhiều nhà "toán học tài tử" đi tìm số XN là số nguyên tố, chẳng hạn $131, 313, 191, 919, \ldots$ Họ đã tìm ra số XN nguyên tố nhỏ nhất có mặt $10$ chữ số là $1023456987896543201$.

  Các bạn thử suy nghĩ: Tại sao chỉ có một số XN nguyên tố có số chẵn chữ số là $11$ mà thôi? *(Hãy xét điều kiện chia hết cho $11$.)*

- Với một số cho trước, nếu lần lượt chuyển chữ số ở đầu trái sang đầu phải ta được các **số quay vòng (số QV)** của số đã cho. Ví dụ số $1337$ có các số quay vòng là $3371, 3713, 7133, 1337$.

  Người ta đi tìm số quay vòng nguyên tố, nghĩa là mọi số quay vòng của nó đều là số nguyên tố chẳng hạn: $113, 199, 337$. Đến nay mới tìm được $23$ số quay vòng nguyên tố.

- **Số toàn đơn (số TĐ)** là số nguyên tố chỉ gồm có chữ số đơn vị. Ví dụ: số gồm $k$ chữ số $1$ là số nguyên tố với $k = 2, 23$ và là hợp số khi $k$ là hợp số hoặc $k = 3, 5, 7, 37$.

  Có vô hạn hay hữu hạn số TĐ? Chưa có câu trả lời.

- **Số đa nguyên tố (ĐNT)** là số nguyên tố mà khi lập các số từ các chữ số này, mỗi chữ số một lần thì được nhiều số nguyên tố nữa. Ví dụ: Số ĐNT $1973$ chứa đến $31$ số nguyên tố ($3, 7, 13, 17, 19, 31, 37, 71, 73, 79, 97, 137, 139, 173, 179, 193, 197, 317, 379, 397, 719, 739, 937, 971, 1973, 3719, 3917, 7193, 9137, 9173, 9371$).

*(Theo Science et Avenir, tháng 8/2000)*

---

### Đính chính

Trong bài *Một số phương pháp tìm cực trị hàm số*, trang 10, THTT số 298 (4/2002) ở lời giải của ví dụ 3 đã biến đổi nhầm, xin được đính chính lại như sau:
$$y = 4\sin 2x - 3\cos 2x + 1 \quad (1); \quad \text{PT } (1) \text{ ẩn } x \text{ có nghiệm khi và chỉ khi } -4 \le y \le 6.$$
Vậy $\max y = 6$, $\min y = -4$. Thành thật xin lỗi độc giả. — *THTT*
