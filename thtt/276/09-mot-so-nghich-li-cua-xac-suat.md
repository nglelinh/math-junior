---
layout: thtt_article
title: "Một số nghịch lí của xác suất"
slug: "09-mot-so-nghich-li-cua-xac-suat"
section: "Toán học và Đời sống"
author: "Nguyễn Duy Tiến (ĐHKHTN–ĐHQG Hà Nội)"
issue: 276
month: "06"
year: 2000
magazine_pages: "11"
pages: "11"
lang: vi
permalink: /thtt/276/09-mot-so-nghich-li-cua-xac-suat/
---

Đầu năm 1988 tôi có dịp vào thăm Quy Nhơn, quê hương của người anh hùng dân tộc Quang Trung và của nhiều nhà thơ: Phạm Hổ, Yến Lan, Vương Linh, Đào Xuân Quý. Hàn Mạc Tử quê ở Quảng Bình (1912–1940) yên nghỉ nơi đây, thơ ông có lẽ còn sống mãi. GS. Lê Văn Thiêm (1918–1992) đã có thời gian sống và làm việc tại Quy Nhơn. Anh bạn cùng đi với tôi nói rằng: Có lẽ Sư phạm Quy Nhơn là trường Đại học đẹp nhất vùng duyên hải nước ta! Trong cảnh đất trời, biển cả hòa quyện vào nhau, tôi thường nghĩ về nghịch lí của cuộc đời:
- Tài ba như Quang Trung mà sao chết lúc còn rất trẻ. Chết rồi mà mồ mả cũng không yên.
- Thơ hay như Hàn Mạc Tử, mà sao lúc sống bị căn bệnh hiểm nghèo đến thế.
- Hiền lành chân thực như GS. Lê Văn Thiêm mà cả cuộc đời lại nghiên cứu Hàm phức.

Thật là tình cờ (ngẫu nhiên!) một người bạn trẻ của tôi, anh Phạm Xuân Bình ở Quy Nhơn đưa cho tôi mượn cuốn sách bằng tiếng Nga: *Các nguyên lí trong lí thuyết xác suất và thống kê toán học* của tác giả Hunggari Gábor J. Székely (*Paradoxes in Probability Theory and Mathematical Statistics*, Budapest, 1986; Bản tiếng Nga, xuất bản năm 1990).

Anh Bình tâm sự với tôi rằng anh biết cuốn sách này rất hay và bổ ích, rất tiếc anh không thạo tiếng Nga, chứ nếu có bản tiếng Anh thì anh đã dịch ra tiếng Việt rồi. Anh Bình đề nghị tôi dịch sách này ra tiếng Việt. Đúng như anh Bình cảm nhận, tôi bị cuốn sách này cuốn hút ngay, vì sách có nhiều nghịch lí thú vị, đơn giản mà rất thực chất, được viết rất khoa học và có nhiều chú thích hay. Tuy nhiên, sách dày 240 trang, lại đề cập nhiều vấn đề, dịch ra tiếng Việt chắc gì đã có nhiều người mua. Tôi hứa với anh Bình là tôi sẽ lần lượt giới thiệu vài nghịch lí có trong cuốn sách trên cho báo Toán học và Tuổi trẻ.

**Nghịch lí 1.** Tung hai con súc sắc cân đối, thì tổng của số các chấm nằm giữa $2$ và $12$. Số $9$ và số $10$ có hai cách biểu diễn khác nhau theo các số $1, 2, 3, 4, 5, 6$. Đó là:
$$9 = 3 + 6 = 4 + 5; \qquad 10 = 4 + 6 = 5 + 5.$$
Tung $3$ con súc sắc cân đối thì $9$ và $10$ có sáu cách biểu diễn khác nhau theo các số $1, 2, 3, 4, 5, 6$. Đó là:
$$\begin{aligned}
9 &= 1 + 2 + 6 = 2 + 2 + 5 = 1 + 3 + 5 = 2 + 3 + 4 = 1 + 4 + 4 = 3 + 3 + 3 \\
10 &= 1 + 3 + 6 = 2 + 3 + 5 = 1 + 4 + 5 = 2 + 4 + 4 = 2 + 2 + 6 = 3 + 3 + 4.
\end{aligned}$$
Vậy thì vì sao $9$ thường xuất hiện nhiều hơn khi tung $2$ con, còn $10$ thì thường xuất hiện nhiều hơn khi tung $3$ con súc sắc?

**Giải thích.** Vấn đề là ở chỗ cần phải tính đến thứ tự xuất hiện các số. Trong trường hợp tung $2$ con thì số $9$ có tới $4$ cách biểu diễn: $9 = 3 + 6 = 6 + 3 = 4 + 5 = 5 + 4$, còn $10$ thì có $3$ cách biểu diễn: $10 = 4 + 6 = 6 + 4 = 5 + 5$ (do đó xác suất xuất hiện $9$ bằng $4/36$, còn xác suất xuất hiện $10$ là $3/36$). Trong trường hợp tung $3$ con thì $9$ có $25$ cách biểu diễn, còn $10$ có $27$ cách (bạn thử tính mà xem).

**Chú thích.**
- Có lẽ Cardano (1501–1576) là người đầu tiên viết sách về xác suất. Tác phẩm *«Sách về trò chơi súc sắc»* của ông xuất bản năm 1663 (tức là 100 năm sau khi ông viết tác phẩm này) được xem là cuốn sách xác suất cổ nhất. Vào thời kì ấy, nghịch lí 1 được xem là cực kì khó giải thích. Cardano và sau đó là Galilei đã tìm ra cách giải thích trên.
- Nhiều nhà toán học lớn đã mắc sai lầm khi giải thích những vấn đề tương tự, trong số đó có Leibniz (người sáng lập ra phép tính vi phân, tích phân), D'Alambert (nhà bách khoa toàn thư Pháp). Chẳng hạn D'Alambert đã từng cho rằng khi tung một đồng tiền hai lần thì xác suất để xuất hiện ít nhất $1$ lần xấp bằng $2/3$, thực ra xác suất này bằng $3/4$ (nhờ bạn tính cụ thể).
- Bài toán về súc sắc có liên quan đến các vấn đề vật lí. Mỗi con súc sắc tương tự như một hạt cơ bản, mỗi mặt của con súc sắc tương ứng với trạng thái của hạt. Trong trường hợp này trò chơi súc sắc tương đương với mô hình Maxwell – Bolzman (M-B). Trong vật lí còn có nhiều mô hình khác như mô hình Bose – Einstein (B-E), Fermi – Dirac (F-D)...
  - Mô hình (M-B) cho rằng các hạt là có thể phân biệt được, và mỗi hạt có thể ở vào trạng thái bất kì.
  - Mô hình (B-E) cho rằng các hạt là không thể phân biệt được (giống như ta không thể phân biệt được các con vi khuẩn) và mỗi hạt có thể ở vào trạng thái bất kì.
  - Mô hình (F-D) cho rằng mỗi trạng thái chỉ dành cho nhiều nhất là $1$ hạt (tức là nếu đã có $1$ hạt ở vào trạng thái $S$ thì các hạt còn lại không được rơi vào trạng thái $S$. Giống như chuyện lấy vợ theo luật hôn nhân; nếu đã có $1$ chàng trai lấy nàng $S$ rồi thì các chàng trai khác không được lấy nàng $S$ nữa).
