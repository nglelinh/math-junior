---
layout: thtt_article
title: "Về bài thi học sinh giỏi toán lớp 12 toàn quốc, 1987–1988"
slug: "02-ve-bai-thi-hsg-toan-lop-12-toan-quoc-1987-1988"
section: "Các kỳ thi toán"
author: "Vũ Đình Hòa"
issue: 170
month: "11–12"
year: 1989
magazine_pages: "3–5"
lang: vi
permalink: /thtt/170/02-ve-bai-thi-hsg-toan-lop-12-toan-quoc-1987-1988/
---

Bài toán số 1 bài thi học sinh giỏi toán toàn quốc năm học 1987–1988 bảng A (lớp 12) như sau:

**Bài 1.** *Có $1988$ con gà được nhốt vào $994$ cái chuồng, mỗi chuồng có $2$ con. Sau mỗi ngày người ta lại thay đổi vị trí của gà sao cho không có $2$ con gà nào đã ở chung chuồng trước đó lại nằm trong cùng một chuồng lần nữa. Hỏi có bao nhiêu cách làm như vậy?*

Thể theo ý kiến của một số thầy giáo, các bạn trẻ yêu toán và theo yêu cầu của tòa soạn, chúng tôi giới thiệu với bạn đọc mấy vấn đề toán học có liên quan tới đề toán nêu trên và mấy ý kiến nhỏ về bài toán đó.

Năm 1950, một nhà toán học tên là Belck đã chứng minh một định lý, mà chúng ta phát biểu dưới ngôn ngữ đời sống như của bài toán thi toàn quốc như sau:

**Định lý Belck (1950).** *Nếu chúng ta có $2n$ con gà thì có $2n - 1$ cách nhốt chúng vào $n$ chuồng, $2$ con một chuồng, sao cho hai con gà bất kỳ được nhốt chung với nhau đúng một lần mà thôi.*

Định lý của Belck chỉ nói đơn thuần về sự tồn tại của một hệ gồm $2n - 1$ cách nhốt gà không vi phạm qui tắc: cấm nhốt lại một đôi gà đã được nhốt chung. Hai điểm không nói đến trong định lý là:

1. Định lý chỉ xây dựng và chỉ ra $2n - 1$ cách nhốt thỏa mãn yêu cầu «$2$ cách nhốt khác nhau không có $2$ con gà cùng một chuồng như nhau».
2. Định lý không khẳng định gì về những phương án khác.

Chúng tôi được biết các thí sinh rất lúng túng không biết hiểu thế nào về chữ «cách» trong bài thi và đã hiểu theo nhiều cách khác nhau. Chẳng hạn:

- Đó là số phương án nhốt có thể chấp nhận được cho ngày thứ hai?
- Đó là số các phương án thực hiện khác nhau có thể có để sao cho ta có thể nhốt gà được theo các ngày kế tiếp nhau (một cách thức nhốt trong nhiều ngày liên tiếp cho tới khi không thể nhốt được nữa là một phương án)?
- Đó là số các bước chuyển chuồng để được một cách nhốt thỏa mãn điều kiện đầu bài cho các ngày hôm sau?
- Đó là số ngày có thể kéo dài được cho tới khi không còn có thể nhốt thỏa mãn yêu cầu đầu bài được nữa?

Phải chăng bài thi của chúng ta là định lý Belck? Nếu quả vậy chúng ta có thể làm rõ nó bằng cách phát biểu sau:

**Bài 2.** *Có $1988$ con gà được nhốt vào $994$ cái chuồng, $2$ con gà được nhốt vào một chuồng. Sau mỗi ngày người ta lại thay đổi vị trí của gà sao cho không có $2$ con gà nào đã ở chung chuồng trước đó lại nằm trong cùng một chuồng lần nữa. Hỏi rằng cứ nhốt như vậy thì kéo dài được bao nhiêu ngày cho đến lúc không thể tiếp tục được nữa?*

Như vậy thấy ngay theo định lý Belck thì con số $1987$ ngày là một nghiệm của bài toán. Tuy vậy bài toán lại còn một chỗ mắc nữa là sự xác định duy nhất của nghiệm $1987$. Phải chăng nếu không nhốt gà theo kiểu của Belck thì mọi phương án khác cũng cho ta $1987$ ngày?

Để làm sáng tỏ vấn đề và để cho dễ kiểm tra chúng ta xét trường hợp $6$ con gà. Các bạn sẽ thấy hai phương án nhốt gà đều thỏa mãn yêu cầu của đầu bài nhưng số ngày có thể tiến hành lại khác nhau. Thật vậy:

### 1) Phương án của Belck

(Với con số $2n$ tùy ý, cách làm tương tự): xét một ngũ giác đều với tâm của nó. Đánh số $1, 2, 3, 4, 5, 6$ cho tâm và $5$ đỉnh của ngũ giác như trong hình 1a.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1: Phương án của Belck trên ngũ giác đều và tâm">
  <figcaption>Hình 1</figcaption>
</figure>

Cứ ứng với một cách nhốt con gà số $1$ với con gà số $i$ ($2 \le i \le 6$), ví dụ $1$ nhốt với $3$, thì các cặp gà tương ứng với trục đối xứng qua $1$ và $i$ được nhốt với nhau, chẳng hạn ứng với $(1, 3)$ là $(2, 4)$ và $(6, 5)$ (xem hình 1b). Như vậy với phương án này ta có được $5$ ngày.

### 2) Phương án không tối ưu

Theo phương án này các con gà được nhốt như sau:

- **Ngày 1:** $(1, 6),\; (2, 3),\; (4, 5)$
- **Ngày 2:** $(1, 2),\; (3, 4),\; (6, 5)$
- **Ngày 3:** $(1, 4),\; (2, 5),\; (3, 6)$

Các bạn có thể thấy ngay là không có cách nào kéo dài thêm $1$ ngày nữa mà không chấp nhận việc nhốt lại đôi gà đã được nhốt chung trong một ngày trước đó. Để kiểm tra ta lấy một lục giác đều $6$ cạnh và nối các đỉnh của nó với nhau. Nếu một đôi gà nào đã được nhốt thì ta xóa cạnh nối $2$ đỉnh tương ứng với nhau. Như vậy ta có được hình sau:

a) Khi chưa nhốt; b) Sau ngày 1; c) Sau ngày 2; d) Sau ngày 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2: Phương án không tối ưu cho 6 con gà qua 3 ngày">
  <figcaption>Hình 2</figcaption>
</figure>

Sau ngày thứ 3 ta còn $2$ tam giác không có đỉnh nào chung, nên không thể tìm được $3$ cạnh đôi một rời nhau, vì cứ $3$ cạnh tùy ý thì có $2$ trong chúng sẽ cùng nằm trong một tam giác, do đó có chung với nhau một đỉnh. Như vậy để đảm bảo sự duy nhất của nghiệm $1987$ ta có bài toán:

**Bài 3.** *Có $1988$ con gà được nhốt vào trong $994$ chuồng, $2$ con gà được nhốt vào $1$ chuồng. Sau mỗi ngày người ta lại thay đổi vị trí của gà sao cho không có hai con gà nào đã ở chung một chuồng lại nằm trong cùng một chuồng lần nữa. Hỏi rằng có thể nhốt như vậy (với phương án tốt nhất) được bao nhiêu ngày?*

Để kết thúc bài báo này các bạn tự chứng minh lấy sự duy nhất của đáp số $1987$ (khá đơn giản), và mời các bạn tiếp tục suy nghĩ thêm bài toán sau:

**Bài 4.** *Với các con số và điều kiện của bài 2 hãy chứng minh rằng có một phương án mà nếu thực hiện nó ta không kéo dài được quá $1491$ ngày.*
