---
layout: thtt_article
title: "Đường đi nào là nhanh nhất?"
slug: "07-duong-di-nao-la-nhanh-nhat"
section: "Toán học và đời sống"
author: "Trần Vũ Thiệu & Hoàng Tụy"
issue: 13
month: "10"
year: 1965
magazine_pages: "11–12"
lang: vi
permalink: /thtt/13/07-duong-di-nao-la-nhanh-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/photos/banner-toan-hoc-va-doi-song.webp' | relative_url }}" alt="Tiêu đề chuyên mục Toán học và đời sống">
</figure>

Trong các số báo trước, các bạn đã biết toán học có thể vận dụng trong việc phân phối và vận chuyển hàng hóa để tiết kiệm chi phí chuyên chở. Tuy nhiên, trong thực tế không phải lúc nào cũng chỉ yêu cầu vận chuyển rẻ nhất. Có những thứ hàng như: hoa quả, rau tươi, thịt cá, v.v... cần phải được vận chuyển nhanh chóng đến các nơi tiêu thụ, lúc đó yêu cầu lại chính là vận chuyển thế nào cho nhanh nhất. Yêu cầu vận chuyển nhanh còn là chủ yếu trong nhiều việc như: tiếp tế lương thực, vũ khí, đạn dược, chuyển quân, v.v... nhất là trong giai đoạn hiện nay cả nước ta đang tiến hành cuộc kháng chiến chống Mỹ cứu nước thì vấn đề đó lại càng quan trọng và có ý nghĩa.

Chẳng hạn, xét mạng lưới giao thông như ở hình vẽ dưới đây: các số ghi bên cạnh mỗi đoạn đường là thời gian cần thiết để đi trên đoạn đường ấy (thời gian đi từ $A$ tới $B$ tốn $6$ giờ, từ $A$ đến $C$ tốn $3$ giờ, v.v...). Ta cần vận chuyển hàng từ địa điểm $A$ tới địa điểm $N$. Nên đi theo những đoạn đường nào thì sẽ nhanh nhất?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/13/figures/fig-11-mang-luoi-duong-di.svg' | relative_url }}" alt="Mạng lưới giao thông từ A(0) đến N(18) với các thế vị và đường đi nhanh nhất">
  <figcaption>Mạng lưới giao thông từ $A$ đến $N$: số trên cạnh là thời gian đi (giờ), số trong ngoặc là thế vị mỗi nút, đường tô đậm là đường đi nhanh nhất dài $18$ giờ.</figcaption>
</figure>

Có bạn nghĩ rằng vấn đề chẳng có gì khó, chỉ việc tìm ra tất cả các đường đi có thể từ $A$ tới $N$, rồi so sánh thời gian đi trên các đường ấy với nhau là có ngay đường đi nhanh nhất. Nhưng cách đó chỉ có thể dùng cho những mạng lưới giao thông đơn giản; còn với những mạng lưới phức tạp, nhiều đường đi lối lại thì liệu cách đó có còn thiết thực không? Bạn làm sao tìm được tất cả các đường đi mà không nhầm lẫn? Và nếu có tìm được thì sẽ mất bao nhiêu thời giờ, bao nhiêu công phu?

Phương pháp sau đây sẽ giúp giải quyết vấn đề đó một cách rất đơn giản và có thể áp dụng cho cả những mạng lưới có hàng nghìn đường đi khác nhau mà vẫn cho kết quả khá nhanh chóng: Ta hãy gọi các ngã ba, ngã tư, v.v... là những «nút» và gán cho mỗi nút một số gọi là «thế vị» như sau: ta cho thế vị của $A$ bằng $0$; sau đó gán cho mỗi nút kề $A$ (tức là $B$ hoặc $C$) một thế vị bằng thời gian đi trên đoạn đường từ $A$ tới nút ấy: thế vị của $B$ bằng $6$, của $C$ bằng $3$; rồi cho mỗi nút kề $B$ (mà chưa có thế vị) một thế vị bằng thế vị của $B$ cộng với thời gian đi trên đoạn đường từ $B$ tới nút ấy: thế vị của $D$ là $6 + 3 = 9$, của $E$ là $6 + 4 = 10$; v.v... và cứ theo cách đó tiếp tục; chẳng hạn, $F$ kề $D$ nên thế vị của $F$ bằng $9 + 5 = 14$; v.v...

Nói chung, một nút chưa có thế vị mà kề một nút đã có thế vị rồi thì được gán cho một thế vị bằng thế vị của nút này cộng thêm thời gian đi trên đoạn đường từ nút này tới nút nói trên. Làm như vậy cho tới khi mọi nút đều có thế vị. Sau đó điều chỉnh các thế vị theo quy tắc: nếu hiệu số các thế vị của hai nút kề nhau (ví dụ $F$ và $E$) lớn hơn thời gian đi trên đoạn đường nối hai nút ấy ($14 - 10 > 2$) thì ta bớt thế vị lớn để cho hiệu số nói trên vừa đúng bằng thời gian này (ở đây ta bớt $14$ còn $12$ để có $12 - 10 = 2$).

Chừng nào còn điều chỉnh được thì cứ điều chỉnh, cho tới khi nào không điều chỉnh được nữa thì thế vị của mỗi nút chính là thời gian ngắn nhất để đi từ $A$ tới nút ấy; nói riêng thế vị của nút $N$ sẽ là thời gian ngắn nhất để đi từ $A$ tới $N$. Lúc đó trên mạng lưới sẽ có một đường đi từ $A$ tới $N$ mà thời gian đi trên mọi đoạn của nó đều bằng hiệu số các thế vị ở hai đầu (đường nét đậm trên hình vẽ): đó chính là đường đi nhanh nhất từ $A$ tới $N$.

Có lẽ bạn sẽ ngạc nhiên: tại sao có thể khẳng định đó là đường đi nhanh nhất? Lý do rất đơn giản bạn ạ! Để tiện việc lý luận ta hãy gọi các nút của mạng lưới là $a_1, a_2, \ldots, a_n$ (với $a_1 = A$, $a_n = N$) và thế vị (sau khi điều chỉnh xong) của các nút $a_i$ là $v_i$; nếu có đường nối hai nút $a_i, a_j$ với nhau thì ta gọi $t(a_i, a_j)$ là thời gian đi trên đoạn đường ấy. Giả sử đường nét đậm (từ $a_1$ tới $a_n$) qua các nút $a_1 = a_{i_1}, a_{i_2}, \ldots, a_{i_p} = a_n$, đường này có tính chất như sau:

$$\begin{cases}
v_{i_2} - v_{i_1} = t(a_{i_1}, a_{i_2}), \\
v_{i_3} - v_{i_2} = t(a_{i_2}, a_{i_3}), \\
\cdots\cdots\cdots\cdots\cdots\cdots\cdots \\
v_{i_p} - v_{i_{p-1}} = t(a_{i_{p-1}}, a_{i_p}).
\end{cases}$$

Từ đó, ta tính được thời gian đi trên đoạn đường nét đậm này là:

$$t(a_{i_1}, a_{i_2}) + t(a_{i_2}, a_{i_3}) + \dots + t(a_{i_{p-1}}, a_{i_p}) = v_{i_p} - v_{i_1} = v_n - v_1 = v_n - 0 = v_n \quad (\text{thế vị của đỉnh } a_n = N). \tag{1}$$

Mặt khác, nếu có một đường đi bất kỳ từ $a_1$ tới $a_n$ qua các nút $a_1 = a_{j_1}, a_{j_2}, \ldots, a_{j_q} = a_n$, thì theo cách xác định các thế vị $v_j$, ta có:

$$\begin{cases}
v_{j_2} - v_{j_1} \le t(a_{j_1}, a_{j_2}), \\
v_{j_3} - v_{j_2} \le t(a_{j_2}, a_{j_3}), \\
\cdots\cdots\cdots\cdots\cdots\cdots\cdots \\
v_{j_q} - v_{j_{q-1}} \le t(a_{j_{q-1}}, a_{j_q}).
\end{cases}$$

Từ đó, ta tính được thời gian đi trên đoạn đường bất kỳ này là:

$$t(a_{j_1}, a_{j_2}) + t(a_{j_2}, a_{j_3}) + \dots + t(a_{j_{q-1}}, a_{j_q}) \ge v_{j_q} - v_{j_1} = v_n - v_1 = v_n - 0 = v_n \quad (\text{thế vị của đỉnh } a_n = N). \tag{2}$$

So sánh $(1)$ và $(2)$ có thể kết luận rằng đường nét đậm (có tính chất đã nêu) chính là đường đi nhanh nhất từ $A$ tới $N$!

*TRẦN VŨ THIỆU*

---

> **Chú thích.** Bài toán này nội dung rất đơn giản và thiết thực, nhưng chỉ mới được phát hiện và giải quyết cách đây chưa đầy 10 năm! Đó cũng là thêm một bằng chứng để nói rằng toán học không phải là một khoa học đã hoàn chỉnh rồi, ở đó khó có phát minh gì mới nữa, mà trái lại toán học hiện nay — và có lẽ mãi mãi sau này — vẫn luôn luôn phát hiện ra nhiều vấn đề mới mẻ, có khi rất đơn giản và thiết thực như vấn đề trên đây.
>
> Cũng cần nói thêm một khía cạnh khác: Giả sử bạn cần truyền một tin tức bí mật từ một đơn vị $A$ tới một đơn vị $N$. Tin tức truyền đi phải qua một mạng lưới thông tin liên lạc gồm nhiều khâu: ở mỗi khâu đều có một phần nguy cơ tin tức bị lộ, và nguy cơ đó ở mỗi khâu có thể khác nhau, cho nên tùy theo cách chọn đường truyền tin mà tin tức được bảo đảm an toàn nhiều hay ít. Thế thì bạn làm sao chọn được đường truyền tin an toàn nhất để tin tức có thể truyền đến nơi đến chốn mà không bị lộ? Bài toán này cũng có ý nghĩa rất thiết thực, và điều đáng chú ý hơn là về nội dung toán học có thể chứng minh rằng nó hoàn toàn trùng với bài toán tìm đường đi nhanh nhất ở trên, và do đó có thể giải bằng phương pháp đã trình bày! Cái kỳ diệu của sự khái quát toán học chính là ở chỗ đó: bằng một công cụ mà giải quyết được hàng loạt vấn đề có khi tưởng rất xa nhau!
>
> *HOÀNG TỤY*
