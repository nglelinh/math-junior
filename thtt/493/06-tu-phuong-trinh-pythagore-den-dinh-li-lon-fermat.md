---
layout: thtt_article
title: "Từ phương trình Pythagore đến định lí lớn Fermat"
slug: 06-tu-phuong-trinh-pythagore-den-dinh-li-lon-fermat
section: "Lịch sử toán học"
author: "Ngô Thúc Lanh (Hà Nội)"
issue: 493
month: "07"
year: 2018
magazine_pages: "13–14"
pages: [15, 16]
lang: vi
permalink: /thtt/493/06-tu-phuong-trinh-pythagore-den-dinh-li-lon-fermat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-lich-su-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

Xét phương trình

$$x^2 = y^2 + z^2. \qquad (1)$$

Ta biết rằng nếu $a$ là cạnh huyền, $b$ và $c$ là các cạnh góc vuông của một tam giác vuông thì theo định lí Pythagore, ta có:

$$a^2 = b^2 + c^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/photo-pythagore.webp' | relative_url }}" alt="Nhà toán học cổ Hy Lạp Pythagore">
  <figcaption>Nhà toán học cổ Hy Lạp Pythagore (580 – 572 tr. CN)</figcaption>
</figure>

Vậy bộ ba $(a, b, c)$ đó là một nghiệm của phương trình $(1)$. Như vậy PT $(1)$ được thỏa mãn bởi tất cả các bộ ba $(a, b, c)$ trong đó $a$ là cạnh huyền, $b$ và $c$ là các cạnh góc vuông của một tam giác vuông.

Nếu $b$ và $c$ là những số nguyên, thì $a$ không nhất thiết là số nguyên. Chẳng hạn, nếu $b = 2$ và $c = 3$, thì $b^2 + c^2 = 2^2 + 3^2 = 4 + 9 = 13$, và không có số nguyên nào mà bình phương bằng $13$. Khi đó $a = \sqrt{13}$ là một số vô tỉ.

Nếu ta yêu cầu rằng nghiệm của PT $(1)$ gồm toàn những số nguyên, thì PT $(1)$ được gọi là phương trình Pythagore.

Các bộ ba số nguyên $(a, b, c)$ là nghiệm của PT Pythagore được gọi là các bộ ba Pythagore và các số $a, b, c$ được gọi là các số nguyên Pythagore.

Nhà toán học cổ Hy Lạp *Platon* ($429 - 348$ tr.CN) đã xác định có vô số bộ ba Pythagore và *Euclid* ($330 - 275$ tr. CN) đã chỉ ra cách tìm tất cả các bộ ba đó, qua việc đưa ra lời giải tổng quát của PT Pythagore như sau:

$$x = k(m^2 + n^2), \quad y = k(m^2 - n^2), \quad z = 2kmn$$

trong đó $k, m, n$ là những số nguyên và $m - n$ là một số lẻ.

Bảng sau đây liệt kê các bộ ba Pythagore $(a, b, c)$ sao cho $a \le 100$, $b \ge c$ và $b, c$ nguyên tố cùng nhau.

| | | | |
|---|---|---|---|
| $(5, 4, 3)$ | $(13, 12, 6)$ | $(17, 15, 8)$ | $(25, 24, 7)$ |
| $(29, 21, 20)$ | $(37, 35, 12)$ | $(41, 40, 9)$ | $(53, 45, 28)$ |
| $(61, 60, 11)$ | $(65, 56, 33)$ | $(65, 63, 16)$ | $(73, 55, 48)$ |
| $(85, 84, 13)$ | $(85, 77, 36)$ | $(81, 80, 39)$ | $(97, 72, 65)$ |

*(Ghi chú số hóa: Bảng giữ nguyên theo bản in; trong đó $(13, 12, 5)$ và $(89, 80, 39)$ là các bộ ba Pythagore tương ứng.)*

Nhà toán học Hy Lạp *Diophantus* ở Alexandria (khoảng $325 - 409$) trong tác phẩm *Số học* của mình đã nghiên cứu phương trình Pythagore. Trong bài toán 8 của sách, khi bình luận về bài toán này, nhà toán học Pháp *Pierre Fermat* ($1601 - 1665$) viết những suy nghĩ của mình xung quanh bài toán đó vào lề cuốn sách như sau:

> "Trái lại, không thể chia một lập phương thành tổng hai lập phương, một lũy thừa bậc 4 thành tổng hai lũy thừa bậc 4, một cách tổng quát, một lũy thừa bất kỳ thành tổng của hai lũy thừa cùng bậc. Tôi đã phát minh ra một phép chứng minh tuyệt diệu (của định lí tổng quát này), nhưng lề này nhỏ quá không thể ghi ra được."

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/photo-fermat.webp' | relative_url }}" alt="Nhà toán học Pháp Pierre Fermat">
  <figcaption>Nhà toán học Pháp Pierre Fermat (1601 – 1665)</figcaption>
</figure>

Khẳng định trên đây là nội dung của định lí được gọi là *định lí lớn Fermat*. Định lí này phát biểu như sau: *"Nếu $n$ là một số nguyên lớn hơn hay bằng $3$, thì phương trình $x^n = y^n + z^n$ không có nghiệm $(x, y, z)$ nào với $x, y, z$ là những số nguyên khác $0$."*

Từ ngày *Fermat* đưa ra định lí đó, hơn 300 năm sau, nhiều nhà toán học lỗi lạc đã tìm ra cách chứng minh nó. Các trường hợp $n = 3$ và $n = 4$ đã được chứng minh bởi *Euler* ($1707 - 1783$) và *Gauss* ($1777 - 1855$), $n = 5$ bởi *Legendre* ($1752 - 1833$) và *Dirichlet* ($1805 - 1859$), $n = 14$ bởi *Dirichlet*, rồi nhiều trường hợp khác bởi *Dirichlet* và *Kronecker* ($1823 - 1891$)...

Năm 1908, *Wolfskehl* đặt ra một giải 100000 Mac để thưởng cho phép chứng minh đầy đủ đầu tiên của *định lí lớn Fermat*. Trước đó, từ 1850, Viện Hàn lâm Khoa học Paris đặt ra một giải thưởng gồm một huy chương Vàng và 300000 francs cho phép chứng minh đầu tiên của định lí này.

Năm 1976, *định lí lớn Fermat* đã được kiểm chứng với tất cả các số tự nhiên $x, y, z$ nhỏ hơn hay bằng $25000$ và với mọi số nguyên tố $n$ nhỏ hơn $125000$.

Năm 1983 *Faltings* nhà toán học người Đức, sinh năm 1954 đã chứng minh rằng với $n \ge 3$ phương trình $x^n = y^n + z^n$ chỉ có một số hữu hạn lời giải nguyên thủy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/photo-faltings.webp' | relative_url }}" alt="Nhà toán học Đức Gerd Faltings">
  <figcaption>Nhà toán học Đức Gerd Faltings (28.07.1954)</figcaption>
</figure>

Cuối cùng, ngày 25/6/1993, nhà toán học Anh là *Andrew Wiles*, sinh năm 1953, từ 1982 là Giáo sư Trường Đại học Princeton (Hoa Kỳ), trình bày trước một cử tọa gồm các nhà toán học ở Cambridge, lời giải của cái mà các nhà chuyên môn gọi đó là "giả thuyết *Taniyama – Shimura*", từ đó suy ra định lí lớn *Fermat* như một hệ luận.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/photo-wiles.webp' | relative_url }}" alt="Nhà toán học Anh Andrew John Wiles">
  <figcaption>Nhà toán học Anh Andrew John Wiles (11.04.1953)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/photo-taniyama.webp' | relative_url }}" alt="Nhà toán học Nhật Bản Yutaka Taniyama">
  <figcaption>Nhà toán học Nhật Bản Yutaka Taniyama (1927 – 1958)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/photo-shimura.webp' | relative_url }}" alt="Nhà toán học Nhật Bản Goro Shimura">
  <figcaption>Nhà toán học Nhật Bản Goro Shimura (23.02.1930)</figcaption>
</figure>

Những người tham dự buổi thuyết trình đó, tuyên bố họ đã được sống một khoảnh khắc hạnh phúc tuyệt vời. Song một số nhà bác học đặt vấn đề nghi ngờ về một số suy diễn của *Wiles*. *Wiles* đã xem xét lại và khắc phục được những thiếu sót trong lập luận của mình. Sau hơn một năm tính toán, *Wiles* đã hoàn thành công trình dài 200 trang của mình. Và đến tháng 10 năm 1994, công trình đó đã được một tập thể chuyên gia do *Simon Kochen* lãnh đạo, công nhận là đúng. Định lí lớn Fermat đã được chứng minh hoàn toàn. *Fermat* đã qua đời từ 329 năm trước.
