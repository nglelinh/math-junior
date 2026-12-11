---
layout: thtt_article
title: "Số học mãi mãi trẻ trung"
slug: "02-so-hoc-mai-mai-tre-trung"
section: "Nói chuyện với bạn trẻ yêu toán"
author: "Hà Huy Khoái"
issue: 141
month: "1–2"
year: 1985
magazine_pages: "2–3"
lang: vi
permalink: /thtt/141/02-so-hoc-mai-mai-tre-trung/
---

Có không ít bạn học sinh nghĩ rằng Số học là lĩnh vực cổ điển của Toán học, đã hoàn thiện từ lâu. Trong lâu đài Toán học ngày nay Số học giữ một vai trò như là một gian phòng trưng bày những dấu tích huy hoàng của những năm tháng xa xưa. Thực ra, Số học — Khoa học về các con số — một trong những lĩnh vực cổ xưa nhất của Toán học, là lĩnh vực mãi mãi trẻ trung. Việc giải những bài toán nổi tiếng của Số học luôn luôn là động lực thúc đẩy các nhà Toán học sáng tạo ra những công cụ mới, những lý thuyết mới. Ngược lại, nhiều kết quả mới nhất của các lĩnh vực khác nhau đã được áp dụng để giải quyết các vấn đề tồn tại của Số học. Trong một bài viết ngắn cho những người không chuyên về Số học, thật khó trình bày những ví dụ điển hình để minh họa những điều vừa nói ở trên. Tuy nhiên, chúng ta cũng sẽ cố gắng tìm hiểu xem một trong những phương hướng hiện đại của Toán học — Giải tích không Asimet đã xuất hiện như thế nào từ những bài toán Số học đơn giản.

Trong Số học, ta thường hay gặp bài toán xét tính chất chia hết. Vì mỗi số nguyên đều viết được thành tích các lũy thừa của các số nguyên tố nào đó nên ta chỉ cần xét tính chất chia hết cho lũy thừa của các số nguyên tố. Giả sử lấy $p$ là một số nguyên tố cố định. Hiển nhiên số $0$ chia hết cho $p^n$ với mọi số tự nhiên $n$ lớn tùy ý. Vì vậy sẽ không quá vô lý nếu ta xem một số $a$ là «nhỏ» khi nó chia hết cho lũy thừa «đủ lớn» của số $p$ (vì lúc đó số $a$ có tính chất «khá gần» số $0$!). Nói cách khác, nếu $a$ chia hết cho $p^n$ và không chia hết cho $p^m$ với $m > n$ còn $b$ chia hết cho $p^m$ thì $b$ có «trị tuyệt đối» nhỏ hơn «trị tuyệt đối» của $a$ (vì lúc đó $b$ «gần số $0$» hơn $a$). Cách quan niệm như vậy dẫn đến định nghĩa sau đây về «trị tuyệt đối» của một số. Có thể thấy rằng một số nguyên $a$ tùy ý luôn luôn biểu diễn được dưới dạng:

$$a = \alpha p^n$$

trong đó $n$ là số nguyên, $\alpha$ không chia hết cho $p$. Khi đó ta định nghĩa «trị tuyệt đối» của $a$ như sau:

$$|a|_p = p^{-n}$$

(chỉ số $p$ ở dưới dấu $|\ |$ dùng để phân biệt với trị tuyệt đối thông thường). Theo định nghĩa này có thể xem $|0|_p = 0$, và một số $a$ là «nhỏ» (gần với $0$) nếu trị tuyệt đối của nó bé. Điều này hoàn toàn tương tự như đối với trị tuyệt đối thông thường. Để làm ví dụ, ta lấy $p = 5$. Khi đó ta có:

$$|5|_5 = 1/5;\quad |10|_5 = 1/5;\quad |125|_5 = 1/125;$$

$$|49|_5 = 1;\quad |50|_5 = 1/25;\quad |51|_5 = 1.$$

Với quan niệm «trị tuyệt đối» như vậy, ta có thể xây dựng các «số $p$-adic» như sau. Ta biết rằng, các số dương, nguyên hay phân số, trong hệ đếm thập phân có thể viết dưới dạng:

$$s = \dots + a_{-n} 10^{-n} + \dots + a_{-1} 10^{-1} + a_0 + a_1 10 + \dots + a_m 10^m, \qquad 0 \le a_i \le 9.$$

*Ví dụ:*

$$1984 = 4 + 8 \cdot 10 + 9 \cdot 10^2 + 1 \cdot 10^3$$

$$6752/317 = 21{,}2996\dots = \dots + 6 \cdot 10^{-4} + 9 \cdot 10^{-3} + 9 \cdot 10^{-2} + 2 \cdot 10^{-1} + 1 + 2 \cdot 10.$$

Tuy nhiên, một tổng dạng $a_0 + a_1 \cdot 10 + \dots + a_n \cdot 10^n + \dots$ không xác định một số nào, vì khi $n$ tăng vô hạn thì số $S_n = a_0 + \dots + a_n \cdot 10^n$ cũng tăng ra vô hạn, và các số $S_{n+1}$ và $S_n$ khác nhau rất nhiều (khi $a_{n+1} \ne 0$). Tình hình sẽ khác đi nếu ta xét các số với «trị tuyệt đối $p$-adic». Thật vậy, xét tổng có dạng:

$$a_0 + a_1 p + \dots + a_n p^n + \dots \qquad (0 \le a_i < p).$$

Đặt $S_n = a_0 + \dots + a_n p^n$. Khi đó ta có:

$$|S_{n+1} - S_n|_p = |a_{n+1} p^{n+1}|_p = \begin{cases} 0 & \text{nếu } a_{n+1} = 0, \\ p^{-n-1} & \text{nếu } a_{n+1} \ne 0. \end{cases}$$

Như vậy, với $n$ càng lớn thì các số $S_{n+1}$ và $S_n$ «càng gần nhau» theo trị tuyệt đối $p$-adic, và do đó có thể xem rằng tổng $a_0 + a_1 p + \dots + a_n p^n + \dots$ xác định một «số $p$-adic» (là giới hạn của $S_n$ khi $n$ tăng lên vô hạn). Đối với tập hợp các số $p$-adic, ta có thể xây dựng các phép tính cộng, trừ, nhân, chia như là đối với các số hữu tỷ. Hơn nữa, có thể thấy rằng mọi số hữu tỷ đều là «số $p$-adic». Thật vậy, nếu $S$ là một số tự nhiên thì luôn luôn có thể viết dưới dạng:

$$S = a_0 + a_1 p + \dots + a_n p^n, \qquad 0 \le a_i < p$$

(viết $S$ dưới dạng «cơ số $p$»).

*Ví dụ:* $p = 5$: $1984 = 4 + 1 \cdot 5 + 4 \cdot 5^2 + 0 \cdot 5^3 + 3 \cdot 5^4$.

Như vậy $S$ là một «số $p$-adic». Mọi số hữu tỷ là thương của hai số nguyên nên cũng là «số $p$-adic».

Môn giải tích toán học xây dựng trên tập hợp các số $p$-adic gọi là «Giải tích $p$-adic», hay là «Giải tích không Asimet». Do đâu mà có tên gọi là «Giải tích không Asimet»? Chắc nhiều bạn đã nghe có môn «Hình học phi Ơclit», trong đó không có tiên đề về đường thẳng song song. Cũng tương tự như vậy, trong «Giải tích không Asimet» không có tiên đề Asimet. Tiên đề Acsimet nói rằng nếu ta đo một đoạn thẳng bằng một đoạn thẳng khác ngắn hơn thì đến lúc nào đấy sẽ vừa vặn hết, hoặc còn dư lại một đoạn ngắn hơn đoạn dùng để đo. Đối với tập hợp các số, điều nói trên thể hiện qua tính chất sau: cho $\alpha, \beta$ là các số sao cho $|\alpha| > |\beta|$. Khi đó có thể biểu diễn $\alpha$ dưới dạng:

$$\alpha = n\beta + \gamma \tag{*}$$

trong đó $n$ là số nguyên, $0 \le |\gamma| < |\beta|$.

Tuy nhiên trong tập hợp các số $p$-adic thì điều nói trên không đúng. Thật vậy, lấy ví dụ đơn giản: $\alpha = 2 \cdot p^5$, $\beta = p^7$ (với $p \ne 2$). Khi đó $|\alpha|_p > |\beta|_p$.

Nếu $\alpha$ có biểu diễn dạng $(*)$ thì

$$\gamma = \alpha - n\beta = 2p^5 - np^7 = p^5(2 - np^2)$$

và $|\gamma|_p = p^{-5} > |\beta|_p = p^{-7}$ — không thỏa mãn yêu cầu của «tiên đề Asimet» đòi hỏi $|\gamma|_p < |\beta|_p$.

Hiện tượng trên có thể xem là một tính chất hơi «kỳ quặc» của tập hợp các số $p$-adic. Những tính chất «kỳ quặc» như vậy có nhiều, và vì thế, trong một thời gian dài, người ta ít để ý đến các số $p$-adic. Tình hình thay đổi hẳn trong khoảng 20 năm gần đây khi giải tích không Asimet xâm nhập vào các lĩnh vực mà thoạt nhìn tưởng như không có gì liên quan. Trước tiên là các vấn đề của *hình học đại số*, mà ở đây không có điều kiện trình bày.

Sự kiện giải tích không Asimet chiếm vị trí xứng đáng trong Toán học vào những thập kỷ gần đây không phải là hiện tượng cá biệt của Số học. Có thể nói trong những năm gần đây, Toán học chứng kiến một thời kỳ «Phục hưng» của các tư tưởng cổ điển, từ Điôphăng, Ơle đến Gauxơ, Poăngcarê,... Nhờ những công cụ hiện đại, người ta nhìn rõ hơn vẻ đẹp của các tư tưởng, các kết quả của Toán học cổ điển và xét chúng không phải như các sự kiện riêng rẽ, mà là trong mối liên hệ sâu sắc với các khái niệm, cấu trúc của Toán học hiện đại. Trong bối cảnh như thế, Số học — một trong những lĩnh vực cổ xưa nhất của toán học — đã có những thay đổi cực kỳ lớn lao. Ngày nay, khó có thể tìm thấy một lĩnh vực nào của Toán học không có ít nhiều liên quan đến Số học, từ những vấn đề lý thuyết trừu tượng nhất đến những vấn đề gần thực tiễn như lý thuyết mật mã, thông tin.

Câu nói của K. Gauxơ (1777–1855), nhà toán học Đức vĩ đại mà người đương thời gọi là «Ông vua của các nhà Toán học», ngày nay vẫn còn đúng: «Số học là bà hoàng của Toán học».
