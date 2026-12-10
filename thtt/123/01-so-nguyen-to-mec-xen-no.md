---
layout: thtt_article
title: "Số nguyên tố Mec-xen-nơ"
slug: "01-so-nguyen-to-mec-xen-no"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Phan Đức Chính"
issue: 123
month: "1–2"
year: 1982
magazine_pages: "1–5"
lang: vi
permalink: /thtt/123/01-so-nguyen-to-mec-xen-no/
---

Báo *THvTT* số 1/1981 có bài thông báo với các bạn về số nguyên tố lớn nhất được biết, đó là số $2^{21701} - 1$, do Nikel và Noll tìm ra năm 1979. Nhiều bạn yêu toán có viết thư hỏi tôi về ý nghĩa của kết quả này.

Các bạn đã biết vai trò quan trọng của các số nguyên tố. Tầm quan trọng càng tỏ rõ hơn với sự phát triển của lý thuyết số và sự xâm nhập của lý thuyết số vào các ngành toán học khác. Vì vậy từ xưa đến nay, các nhà toán học, từ thế hệ này sang thế hệ khác, đã bỏ nhiều công sức để nghiên cứu các số nguyên tố.

Cách đây hơn hai nghìn năm, nhà toán học cổ đại Ơ-clit đã chứng minh rằng có vô số số nguyên tố. Các bạn đã biết chứng minh của Ơ-clit, đó là một cách chứng minh kiểu mẫu về sự tồn tại của một đối tượng toán học, tuy không cho phép chỉ ra cụ thể đối tượng ấy.

Vấn đề đầu tiên được đặt ra là tìm cách «tóm gọn» tất cả các số nguyên tố. Ở đây có kết quả nho nhỏ: dùng phương pháp «sàng»! Các bạn đã biết kiểu «sàng Ê-ra-tô-xten»: viết các số tự nhiên từ $2$ trở đi thành dãy, số $2$ là nguyên tố; ta sàng lượt thứ nhất: gạch đi các bội của $2$, số đầu tiên còn lại (số $3$) là nguyên tố; ta sàng lượt thứ hai: gạch đi các bội của $3$, số đầu tiên còn lại (số $5$) là nguyên tố; ta sàng lượt thứ ba: gạch đi các bội của $5$, số đầu tiên còn lại (số $7$) là nguyên tố, và cứ thế mãi...

Xin giới thiệu với các bạn một kiểu sàng khác, coi như bài tập:

**BÀI TOÁN.** *Trong dãy tự nhiên, ta bỏ đi:*

- *tất cả các lũy thừa của $2$:*

$$2^0,\; 2^1,\; 2^2,\; 2^3,\; \ldots,\; 2^n,\; \ldots$$

- *tất cả các số có dạng $uv - \dfrac{u(u-1)}{2}$, trong đó $u, v$ là hai số tự nhiên thỏa mãn điều kiện $3 \leqslant u \leqslant v$.*

*Chứng minh rằng sau khi loại bỏ các số đã nêu, trong dãy số tự nhiên còn lại và chỉ còn lại tất cả các số nguyên tố lẻ.*

Như các bạn thấy, các kiểu sàng này hơi... thủ công nghiệp!!! Đúng hơn, chúng không cho phép phát hiện thêm một tính chất nào đó của số nguyên tố có thể đóng góp cho sự phát triển của lý thuyết số cũng như của toán học.

Các nhà toán học thời trước đã từng có ý nghĩ: ký hiệu $p_n$ là số nguyên tố thứ $n$, tức là:

$$p_1 = 2,\; p_2 = 3,\; p_3 = 5,\; p_4 = 7,\; p_5 = 11,\; p_6 = 13,\; \ldots$$

hãy tìm một *công thức đơn giản* biểu diễn $p_n$ qua $n$. Chưa cần nói rõ thế nào là *công thức* (vì nó còn phụ thuộc vào trình độ phát triển của toán học), nhưng chỉ với tiêu chuẩn *đơn giản*, với tất cả mọi nhân nhượng có thể chấp nhận được, thì ý nghĩ hay yêu cầu nói trên đã thất bại: cho đến nay người ta «chưa» tìm ra được, và hiện nay người ta đã bỏ ý định «điên rồ» đi tìm một công thức đơn giản như vậy!

Đành hạ thấp yêu cầu: tìm một công thức đơn giản, phụ thuộc vào số tự nhiên $n$, cho ta những số nguyên tố với mọi $n = 1, 2, 3, \ldots$ Khi đó ta sẽ được một dãy vô hạn, gồm toàn những số nguyên tố. Tuy ở đây ta không được *tất cả* các số nguyên tố, nhưng một công thức đơn giản ấy (nếu có!) chắc chắn sẽ đóng góp nhiều cho lý thuyết số cùng nhiều ngành toán học khác. Tiếc thay điều đó đến nay vẫn chưa thành sự thật!

Cách đây ba trăm năm, nhà toán học Fec-ma đã nghĩ rằng dãy số (sau này gọi là dãy Fec-ma)

$$F_n = 2^{2^n} + 1 \qquad (n = 0, 1, 2, \ldots)$$

gồm toàn những số nguyên tố: Fec-ma đã thử vài số đầu $F_0 = 3$, $F_1 = 5$, $F_2 = 17$, $F_3 = 257$, $F_4 = 65537$. Nhưng năm 1732, nhà toán học Ơ-le phát hiện ra rằng số $F_5 = 4\,294\,967\,297$ là một hợp số: quả vậy, $F_5 = 641 \cdot 6\,700\,417$.

Số nguyên tố Fec-ma được đặc biệt chú ý nhờ một kết quả tuyệt diệu của nhà toán học Gau-xơ, giải quyết một bài toán đặt ra từ thời cổ đại: *để chia được đường tròn bằng thước và compa ra $n$ phần bằng nhau, điều kiện cần và đủ là trong phân tích số $n$ ra thừa số nguyên tố, không có các thừa số nguyên tố khác với $2$ và với các số nguyên tố Fec-ma.*

Không có một phương pháp đơn giản để biết được trong các số Fec-ma, số nào là nguyên tố, số nào là hợp số. Dù sao có một kết quả đáng lưu ý:

**MỆNH ĐỀ 1.** *Nếu số $F_n$ là nguyên tố, thì nó phải là ước của $3^{2^{2^n - 1}} + 1$.*

Như vậy mệnh đề 1 cho ta một điều kiện *cần* để số $F_n$ là nguyên tố, tiếc rằng đó không phải là một điều kiện *đủ*. Nói cách khác, mệnh đề 1 cho phép phát hiện một số những số Fec-ma hợp số, nếu thực hiện được phép chia hai số nói trên và phép chia là có dư. Đúng là việc phát hiện các số Fec-ma hợp số có phần «dễ dàng» hơn việc phát hiện các số Fec-ma nguyên tố: cho đến nay, người ta không biết các số Fec-ma nguyên tố nào ngoài 5 số «tầm thường» $F_n$ với $n = 0, 1, 2, 3, 4$, trong lúc đó người ta biết gần 40 số Fec-ma hợp số, chẳng hạn các số $F_n$ với $5 \leqslant n \leqslant 16$ đều là những hợp số. Số $F_{17}$ có $39\,457$ chữ số (trong dạng thập phân), hiện nay các máy tính điện tử chưa có khả năng làm phép chia số $3^{2^{2^{17}-1}} + 1 = 3^{2^{131\,071}} + 1$ (có hơn $10^{39\,455}$ chữ số) cho số $F_{17}$ để sử dụng được mệnh đề 1, vì vậy cho đến nay người ta chưa biết $F_{17}$ là số nguyên tố hay là hợp số: nếu chẳng hạn may mắn ra, $F_{17}$ là nguyên tố, thì nó sẽ là số nguyên tố lớn hơn rất nhiều so với số $2^{21701} - 1$, số này chỉ có... $6533$ chữ số! Số $F_{1945}$ (có hơn $10^{584}$ chữ số) là hợp số: để chứng tỏ điều đó, người ta không thể sử dụng mệnh đề 1, mà chứng minh rằng nó chia hết cho $5 \cdot 2^{1947} + 1$ (số này là nguyên tố). Đây cũng là phương pháp chung để chứng tỏ một $F_n$ nào đó là hợp số: như vậy ta hiểu rằng việc áp dụng mệnh đề 1 rất hạn chế.

Dãy Fec-ma là một dãy con của dãy

$$u_n = 2^n + 1 \qquad (n = 1, 2, 3, \ldots). \tag{1}$$

Nếu $n$ chứa một thừa số lẻ lớn hơn $1$, chẳng hạn $n = kd$, với $d$ lẻ lớn hơn $1$, ta chứng minh dễ dàng rằng $u_n = 2^{kd} + 1$ chia hết cho $2^k + 1$, như vậy nó là một hợp số. Nói cách khác, dãy $(1)$ chứa vô số những hợp số, các số nguyên tố trong dãy $(1)$ chỉ có thể là những số $u_n$ ứng với $n$ không có thừa số lẻ, tức là $n = 2^m$, khi đó $u_n = 2^{2^m} + 1 = F_m$. Tóm lại trong dãy $(1)$ cho đến nay người ta mới chỉ biết vẻn vẹn có $5$ số nguyên tố!

Dãy $(1)$ gợi ý dãy

$$M_n = 2^n - 1 \qquad (n = 1, 2, 3, \ldots),$$

gọi là *dãy Mec-xen-nơ*. Như vậy

$$M_1 = 1,\; M_2 = 3,\; M_3 = 7,\; M_4 = 15,\; M_5 = 31,\; M_6 = 63,\; \ldots$$

Nếu $n$ là một hợp số, chẳng hạn $n = ab$, với $a, b$ là những số tự nhiên lớn hơn $1$ và nhỏ hơn $n$, thì $M_n = 2^{ab} - 1$ chia hết cho $2^a - 1$, do đó $M_n$ là một hợp số. Lập luận này chứng tỏ rằng dãy Mec-xen-nơ chứa vô số những hợp số, và đồng thời chứng tỏ rằng:

**MỆNH ĐỀ 2.** *Nếu $M_p$ là số nguyên tố, thì $p$ phải là số nguyên tố.*

Cũng tiếc rằng đây không phải là điều kiện đủ để $M_p$ là nguyên tố: chẳng hạn

$$M_{11} = 2^{11} - 1 = 2047 = 23 \cdot 89.$$

Vậy có tiêu chuẩn nào để biết với $p$ nguyên tố, $M_p$ là nguyên tố hay là hợp số? Ở đây tình hình có chút khả quan hơn so với các số Fec-ma. Trước hết ta có:

**MỆNH ĐỀ 3.** *Nếu $p$ và $2p + 1$ là những số nguyên tố, ngoài ra $2p + 1$ có dạng $8k + 7$, thì $M_p$ chia hết cho $2p + 1$ (và do đó $M_p$ là một hợp số).*

Mệnh đề này cho phép phát hiện ra hàng loạt những số Mec-xen-nơ hợp số: chẳng hạn $M_{23}$ (chia hết cho $47$), $M_{83}$ (chia hết cho $167$), $M_{131}$ (chia hết cho $263$), $M_{179}$ (chia hết cho $359$), $M_{191}$ (chia hết cho $383$), $M_{239}$ (chia hết cho $479$), ...

Với mệnh đề 3, người ta hy vọng, nhưng chưa chứng minh nổi, rằng có vô số những $M_p$ hợp số với $p$ nguyên tố, bởi vì chưa chứng minh nổi rằng có vô số số nguyên tố $p$ sao cho $2p + 1$ nguyên tố, chưa nói đến yêu cầu $2p + 1$ phải có dạng $8k + 7$.

Việc xác định các số Mec-xen-nơ hợp số hiển nhiên không thú vị bằng việc xác định các số Mec-xen-nơ nguyên tố. Có một kết quả nổi tiếng, mới tìm ra cách đây khoảng bốn chục năm bởi hai nhà toán học Lucas và Lehmer:

**ĐỊNH LÝ LUCAS – LEHMER.** *Giả sử $p$ là một số nguyên tố lẻ. Điều kiện cần và đủ để $M_p$ nguyên tố là: $M_p$ là ước của số hạng thứ $p - 1$ của dãy $v_n$ ($n = 1, 2, 3, \ldots$), dãy này được xác định bởi các điều kiện:*

$$v_1 = 4, \qquad v_{n+1} = v_n^2 - 2 \quad \text{khi } n = 1, 2, 3, \ldots$$

Vì không thể biểu diễn trực tiếp và đơn giản $v_n$ qua $n$, nên người ta áp dụng định lý Lucas – Lehmer như sau: $M_p$ là ước của $v_{p-1}$ khi và chỉ khi $M_p$ là ước của $r_{p-1}$, trong đó dãy $r_n$ ($n = 1, 2, \ldots$) được xác định bởi: $r_1 = 4$, $r_{n+1}$ là số dư trong phép chia $r_n^2 - 2$ cho $M_p$ (các bạn dùng khái niệm đồng dư để chứng tỏ điều đó).

Thành thử trong việc áp dụng định lý Lucas – Lehmer, ta chỉ phải bình phương những số nhỏ hơn $M_p$, làm phép trừ cho $2$, rồi chia cho $M_p$, lấy số dư, và cứ tiếp tục như thế! Dĩ nhiên không thể thực hiện các phép tính này bằng tay khi $p$ đủ lớn: ngay với $M_{13} = 8191$, bạn chẳng nên làm như vậy, tốt nhất bạn hãy tra một bảng số nguyên tố (thường có trong bảng lôgarit với $5$ số thập phân), bạn sẽ thấy rằng $M_{13}$ là số nguyên tố! Nhưng dù bạn có trong tay bảng $6$ triệu số nguyên tố đầu tiên của Baker – Grunberger (bảng lớn nhất hiện nay không thể in thành sách, chỉ có dưới dạng micrôfim, số nguyên tố thứ $6$ triệu là $p_{6\,000\,000} = 104\,395\,301$), và bạn có thể tính bằng tay trong vài phút số $M_{31} = 2\,147\,483\,647$, thì bạn chẳng biết $M_{31}$ là nguyên tố hay là hợp số, và chắc chắn bạn không có ý định áp dụng bằng tay định lý Lucas – Lehmer! Bậc tiền bối Ơ-le, sống trước Lucas – Lehmer hai thế kỷ, đã dùng lý thuyết chỉ số để chứng minh rằng $M_{31}$ là số nguyên tố, nó là số nguyên tố lớn nhất được biết thời đó.

Sự xuất hiện các máy tính điện tử đã giúp cho việc áp dụng trực tiếp định lý Lucas – Lehmer: ngay sau khi phát minh ra máy tính điện tử (máy thế hệ thứ nhất), người ta đã thử định lý trên máy cho số $M_{101}$ (có $31$ chữ số), và thấy rằng nó là hợp số. Khi Nikel và Noll công bố số $M_{21701}$, các nhà toán học Tukerman và Lehmer (vẫn là nhà toán học tìm ra định lý trên; còn có nhà toán học D. N. Lehmer (bố), tác giả bảng tất cả các số nguyên tố nhỏ hơn $10$ triệu, xuất bản năm 1909) cũng dùng định lý ấy để kiểm nghiệm trên máy tính điện tử thế hệ thứ ba, và đã phải dùng khoảng $4400$ giờ máy!

Hiện nay người ta biết $25$ số nguyên tố Mec-xen-nơ, đó là các số $M_p$ ứng với $p = 2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213$ (tìm ra năm 1969), $19937$ (tìm ra năm 1971 bởi Tukerman) và $21701$. Các số từ $M_{521}$ trở đi đều được phát hiện nhờ máy tính điện tử.

Dù sao người ta cũng biết được nhiều số nguyên tố Mec-xen-nơ hơn là số nguyên tố Fec-ma, và hy vọng tuy có phần rất mỏng manh rằng có vô số số nguyên tố Mec-xen-nơ. Có thời người ta cho rằng nếu $M_p$ là số nguyên tố, thì $M_{M_p}$ cũng là số nguyên tố: điều đó đúng cho $4$ số nguyên tố Mec-xen-nơ đầu tiên. Song năm 1953 Wheeler dùng định lý Lucas – Lehmer trên máy tính điện tử đã chứng tỏ rằng số $M_{M_{13}} = 2^{8191} - 1$ (có $2466$ chữ số) là hợp số! Năm 1957 người ta đã chứng minh được rằng số $M_{M_{17}}$ chia hết cho $1768(2^{17} - 1)$ và số $M_{M_{19}}$ chia hết cho $120(2^{19} - 1)$. Hiện giờ người ta hy vọng rằng tất cả các số $q_0, q_1, q_2, \ldots$, trong đó $q_0 = 2$, $q_{n+1} = 2^{q_n} - 1$ ($n = 0, 1, 2, \ldots$) đều là số nguyên tố! Điều đó đúng cho $q_0 = 2$, $q_1 = 2^2 - 1 = 3$, $q_2 = 2^3 - 1 = 7$, $q_3 = 2^7 - 1 = 127$, $q_4 = 2^{127} - 1 = M_{127}$. Đến số $q_5 = 2^{M_{127}} - 1$ có hơn $10^{37}$ chữ số, người ta đành chịu, không thể kiểm nghiệm nổi nó là nguyên tố hay là hợp số!

Các bạn có thể hỏi: vì sao khi đi tìm số nguyên tố lớn nhất, người ta chỉ chú ý đến các số Mec-xen-nơ mà không tìm các số dạng khác? Đó là vì ba nguyên nhân:

1. Để chứng tỏ rằng số $N$ là nguyên tố, về mặt nguyên tắc, người ta phải dùng cách sàng Ê-ra-tô-xten, nói cách khác, phải kiểm nghiệm rằng $N$ không có ước nguyên tố $p \leqslant \sqrt{N}$. Không nói đến sự tốn kém, nhưng việc làm này không thể thực hiện được khi $N$ có hơn hai chục chữ số: cho đến nay, người ta chưa biết *tất cả* các số nguyên tố có từ mười chữ số trở xuống.

Cuối thế kỷ 18, nhà toán học Leibniz đã chứng minh:

**ĐỊNH LÝ LEIBNIZ.** *Để số tự nhiên $p > 2$ là nguyên tố, điều kiện cần và đủ là số $(p-2)! - 1$ chia hết cho $p$.*

Định lý Leibniz không phải là một công cụ có hiệu lực để phát hiện những số nguyên tố lớn: quả vậy, người ta đã biết tất cả các số nguyên tố nhỏ hơn $10^8$ (bảng Baker – Grunberger); đối với các số $N > 10^8$, để áp dụng định lý Leibniz, ta phải tính $(N - 2)!$, có thể coi rằng $N - 2 = n > 10^8$ và ta có

$$n! > \left(\frac{n}{3}\right)^n > \left(\frac{10^8}{3}\right)^{10^8} > 10^{7 \cdot 10^8}$$

nói cách khác, $(N - 2)!$ có hơn $7 \cdot 10^8$ chữ số, có lẽ còn lâu lắm các máy tính điện tử mới có khả năng làm việc với các số này!

Như vậy chỉ có việc kiểm nghiệm các số Mec-xen-nơ, nhờ định lý Lucas – Lehmer, mới thực hiện được theo khả năng của máy tính điện tử, máy càng «mạnh» thì càng có điều kiện tìm ra số nguyên tố Mec-xen-nơ lớn hơn.

2. Số Mec-xen-nơ có dạng khá đơn giản: nó là một lũy thừa của $2$ trừ đi $1$. Điều này rất thuận tiện cho các máy tính điện tử: chúng làm việc với hệ đếm theo cơ số $2$ (vì mạch điện có hai trạng thái: hoặc đóng, hoặc mở).

3. Trong lý thuyết số, số Mec-xen-nơ có liên quan với các số *hoàn chỉnh*. Một số tự nhiên $P$ được gọi là hoàn chỉnh nếu nó bằng tổng tất cả các ước tự nhiên nhỏ hơn $P$ của số $P$. Các số hoàn chỉnh đã được quan tâm ngay từ thời Ơ-clit: theo ngôn ngữ hiện đại, Ơ-clit đã chỉ ra rằng nếu $M_p$ là một số Mec-xen-nơ [nguyên tố], thì $2^{p-1}M_p$ là một số hoàn chỉnh (chẵn). Thế kỷ 18, Ơ-le đã chứng minh chặt chẽ: tất cả các số hoàn chỉnh chẵn là tất cả các số trên. Thành thử biết được bao nhiêu số nguyên tố Mec-xen-nơ, ta biết được chừng ấy số hoàn chỉnh chẵn. Mặt khác cho đến nay, người ta vẫn chưa biết có hay không có số hoàn chỉnh lẻ. Có điều thú vị là người ta đã chứng minh rằng: nếu có ít nhất một số hoàn chỉnh lẻ, thì ắt phải có vô số số hoàn chỉnh lẻ!

Bây giờ xin nói thêm với các bạn về tính «đơn giản» của dãy số Mec-xen-nơ. Về mặt lý thuyết thuần túy, đương nhiên còn có nhiều dãy số đơn giản hơn. Chẳng hạn dãy

$$n^2 + 1 \qquad (n = 0, 1, 2, \ldots)$$

Dãy này chứa vô số những hợp số, chẳng hạn các số hạng ứng với $n$ tận cùng bằng $1, 2, 3, 5, 7, 8, 9$ (trừ trường hợp $n = 1, 2$), hoặc $n = 2m^2$ với $m > 1$, bởi vì khi đó $n^2 + 1 = 4m^4 + 1 = (2m^2 + 1)^2 - 4m^2 = (2m^2 + 2m + 1) \times (2m^2 - 2m + 1)$. Nhưng dãy ấy cũng chứa nhiều số nguyên tố, chẳng hạn:

$$1^2 + 1 = 2,\; 2^2 + 1 = 5,\; 4^2 + 1 = 17,\; 6^2 + 1 = 37,\; 10^2 + 1 = 101,\; 14^2 + 1 = 197,\; 16^2 + 1 = 257,\; 20^2 + 1 = 401,\; \ldots$$

Dãy này chứa vô số số nguyên tố chăng? Người ta nghĩ như vậy, nhưng chưa chứng minh nổi! Người ta cũng chưa biết một điều kiện cần và đủ, có hiệu lực, cho biết $n^2 + 1$ là một số nguyên tố, đặc biệt cho phép phát hiện những số nguyên tố lớn dạng $n^2 + 1$.

Còn có một loại dãy số rất đơn giản, mà các bạn đều biết: các cấp số cộng

$$a + nd \qquad (n = 0, 1, 2, \ldots).$$

Các dãy số tự nhiên, dãy số chẵn, dãy số lẻ, ... đều là cấp số cộng. Có thể chứng minh dễ dàng rằng bất cứ cấp số cộng nào (với $a$ và $d$ là những số tự nhiên) đều chứa vô số những hợp số. Người ta không biết một điều kiện cần và đủ, có hiệu lực, cho phép xác định một số hạng $a + nd$, dù của một cấp số cộng cụ thể, là số nguyên tố. Thế nhưng năm 1837, nhà toán học Đi-rich-lê đã chứng minh:

**ĐỊNH LÝ ĐI-RIC-LÊ.** *Nếu $a$ và $d$ là hai số tự nhiên nguyên tố cùng nhau, thì cấp số cộng $a + nd$ ($n = 0, 1, 2, \ldots$) chứa vô số số nguyên tố.*

Kết quả này được đánh giá là một thành tựu rực rỡ của lý thuyết số. Người ta càng thấm thía với kết quả ấy hơn, vì bây giờ đã gần hết thế kỷ 20, ngoài các cấp số cộng nói trên, trong các dãy số đơn giản thường gặp, người ta chưa chứng minh nổi có một dãy số nào đó chứa vô số số nguyên tố!

Tuy kết quả phát biểu đơn giản, nhưng để chứng minh, Đi-rich-lê phải vận dụng đến những kiến thức khá cao siêu, ở trình độ trên đại học. Đối với vài cấp số cộng cụ thể, phép chứng minh có thể đơn giản hơn: chẳng hạn các bạn có thể chứng minh dễ dàng các dãy số $4k + 3$ ($k = 0, 1, 2, \ldots$) hay $6k + 5$ ($k = 0, 1, 2, \ldots$) chứa vô số số nguyên tố. Vì vậy năm 1948, nhà toán học Selberg chứng minh lại định lý Đi-rich-lê bằng phương pháp sơ cấp: cách chứng minh ấy đã mang lại vinh dự lớn cho Selberg và mở đầu một phương hướng nghiên cứu mới trong lý thuyết số: chứng minh (các kết quả mới và cũ) bằng phương pháp sơ cấp. Gọi là «sơ cấp», nhưng với trình độ phát triển toán học hiện nay, các bạn cần hiểu là: dùng các kiến thức toán học ở ba hay bốn năm đầu ở đại học.

Tóm lại, các bạn thấy hiện giờ chỉ đối với các số Mec-xen-nơ, ta mới có một tiêu chuẩn có hiệu lực cho phép xác định số ấy là nguyên tố hay không nguyên tố: định lý Lucas – Lehmer. Vì vậy nếu trong một vài năm tới có ai đó tìm ra số nguyên tố lớn hơn, thì không phải là nhà tiên tri, các bạn có thể tiên đoán đó lại là một số nguyên tố Mec-xen-nơ!
