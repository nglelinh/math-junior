---
layout: thtt_article
title: "Định lí \"Fecma nhỏ\" và số Camical"
slug: "09-dinh-li-fecma-nho-va-so-camical"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Tạ Hồng Quảng (Hà Nội)"
issue: 213
month: "3"
year: 1995
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/213/09-dinh-li-fecma-nho-va-so-camical/
---

Ngày 18 tháng 10 năm 1640, Fecma (Fermat) trong bức thư gửi cho nhà toán học Frenicle đã trình bày một kết quả sau đây:

> Nếu $p$ là số nguyên tố và $a$ là số nguyên thì $p$ là ước của $a^p - a$.

Kết quả trên về sau được gọi là **định lí "Fecma nhỏ"**. Đây là một trong những định lí cơ sở và đẹp đẽ nhất của số học. Trước Fecma, vào khoảng 500 năm trước Công nguyên, người Trung Quốc đã sử dụng định lí sau đây: *Nếu $p$ là một số nguyên tố lẻ thì $p$ là ước của $2^{p-1} - 1$.* Hơn thế nữa, người Trung Quốc còn khẳng định chiều ngược lại: *Nếu $p$ là số lẻ và $p$ là ước của $2^{p-1} - 1$ thì $p$ là số nguyên tố!* Kết quả này người ta không chứng minh mà chỉ rút ra từ việc quan sát tính đúng đắn của nó với vài trăm số tự nhiên đầu tiên.

Đương thời với Fecma, nhiều nhà toán học vẫn tin định lí trên của người Trung Quốc là đúng! Có lẽ Fecma cũng nghĩ như vậy nên ông đã khẳng định rằng số $F_n = 2^{2^n} + 1$ ($n = 1, 2, 3, \dots$) là số nguyên tố với mọi $n$ nguyên dương, bởi vì Fecma đã chứng minh được rằng $F_n$ là ước của $2^{F_n} - 2$ *(bạn đọc có thể tự chứng minh điều này)*. Tuy nhiên, mãi đến tận năm 1830 người ta mới chỉ ra rằng định lí Trung Quốc nói trên không đúng nữa vì số $341 = 11 \cdot 31$ là hợp số đồng thời lại là ước số của $2^{340} - 1$.

Lúc này các nhà toán học đặt ra câu hỏi sau đây: *Nếu $p$ là số tự nhiên lẻ và $p$ là ước của $a^p - a$ với mọi $a$ nguyên thì $p$ có phải là số nguyên tố hay không?* Nếu điều đó đúng thì định lí này cho ta một tiêu chuẩn để kiểm tra một số tự nhiên $p$ có phải là số nguyên tố hay không. Năm 1899, một nhà toán học tên Korelt (Korselt) chứng minh được kết quả sau đây:

> **Định lí Korelt:** Số nguyên $n > 1$ là ước của $a^n - a$ với mọi $a$ nguyên khi và chỉ khi $n$ không có ước chính phương lớn hơn $1$ và nếu $r$ là ước nguyên tố của $n$ thì $(r - 1)$ là ước của $(n - 1)$.

Tất nhiên các số nguyên tố thỏa mãn các điều kiện của định lí Korelt. Liệu có phải chỉ có các số nguyên tố mới có tính chất này hay không? Năm 1910, nhà toán học tên là Camical (Carmichael) đã tìm được một hợp số thỏa mãn các điều kiện của định lí Korelt: đó là số

$$561 = 3 \cdot 11 \cdot 17$$

*(từ đây rút ra kết luận $a^{561} - a$ chia hết cho $561$ với mọi số $a$ nguyên!)*. Sau kết quả của Camical, người ta đổ xô đi tìm các hợp số như vậy và từ đấy các hợp số thỏa mãn các điều kiện của định lí Korelt được gọi là **số Camical** (Carmichael number).

Một câu hỏi được đặt ra cho các nhà toán học là: *Tồn tại vô hạn hay hữu hạn các số Camical?* Năm 1936, nhà toán học tên là Chernik (Chernick) tìm được một điều kiện cho phép tìm một lớp các số Camical:

> **Định lí Chernik:** Giả sử $m$ là số nguyên dương và tất cả các số $p = 6m + 1$, $q = 12m + 1$ và $r = 18m + 1$ là các số nguyên tố, khi đó số $pqr$ là số Camical.

Trong những năm gần đây, dựa trên những thành tựu về máy tính điện tử, người ta đã tìm được hàng ngàn số Camical. Năm 1993, nhà tin học Richard Pinch công bố một danh sách gồm $105\,212$ số Camical. Khi này mọi người đều tin rằng số Camical là vô hạn. Tuy nhiên mãi gần đây, ba nhà toán học là W. R. Alford, Andrew Granville, Carl Pomerance mới chứng minh được rằng quả thật số Camical là vô hạn. Các nhà toán học trên còn đi xa hơn điều khẳng định này:

> **Định lí Alford – Granville – Pomerance:** Nếu kí hiệu $C(n)$ là số các số Camical không vượt quá $n$, thì tồn tại số $M$ sao cho với mọi $n > M$ ta có bất đẳng thức:
>
> $$C(n) > n^{2/7}. \qquad (1)$$

Định lí trên được công bố trên tạp chí toán học của Mĩ: *Annals of Mathematics* 140 (1994), Ser. 2, Volume 139, 703–722.

Các câu hỏi mới được đặt ra là:
- Có thể đánh giá $(1)$ tốt hơn không?
- Có thể chỉ ra được công thức cho phép tìm tất cả các số Camical không?

Biết đâu trong các bạn trẻ đọc bài báo này có người tìm được lời giải cho các câu hỏi trên!
