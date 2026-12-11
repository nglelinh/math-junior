---
layout: thtt_article
title: "Mật mã khóa công khai — Một ứng dụng bất ngờ của số học"
slug: "08-mat-ma-khoa-cong-khai"
section: "Toán học và đời sống"
author: "Đặng Hùng Thắng (Đại học Quốc gia – Hà Nội)"
issue: 222
month: "12"
year: 1995
magazine_pages: "16"
pages: "16"
lang: vi
permalink: /thtt/222/08-mat-ma-khoa-cong-khai/
---

Thế giới của những con số thật huyền ảo, kì lạ và hấp dẫn. Đã có nhiều vẻ đẹp bí ẩn được phát hiện và còn biết bao điều bí ẩn chứa đựng trong dãy số $1, 2, 3, \dots$ Số học, vị nữ hoàng của toán học, mặc dù đã 3000 tuổi mà sắc đẹp lộng lẫy của nó vẫn còn quyến rũ biết bao nhiêu tài năng. Vẻ đẹp của số học làm say lòng nhiều người, từ những nhà toán học lỗi lạc nhất đến đông đảo các bạn yêu toán. Phải chăng sự hấp dẫn của số học là ở chỗ nhiều mệnh đề của nó được phát biểu rất đơn giản ai cũng hiểu được mà để chứng minh thì phải sử dụng những công cụ toán học hiện đại nhất, những kĩ thuật "cao cường" nhất? Mặt khác, nhiều bạn trẻ chắc đã cảm nhận sự thích thú khó tả khi tìm ra được một cách giải đơn giản bất ngờ của một bài toán số học khó, tưởng chừng phải dùng đến các kiến thức cao siêu.

Trong bài báo này tôi muốn giới thiệu với các bạn một vẻ đẹp khác của số học thực hơn, trần tục hơn mà có lẽ ít bạn được biết tới. Đó là việc ứng dụng của số học vào một lĩnh vực rất quan trọng của đời sống: lĩnh vực bảo mật thông tin.

Hiện nay nhiều tổ chức quân sự, kinh tế, tài chính hay các cơ quan chính phủ khi truyền đi các tin tức tối mật của mình thường sử dụng một loại mật mã gọi là mật mã công khai viết tắt là **RSA**, do ba nhà khoa học Rivest, Shamir và Adleman đề xuất. Ưu điểm nổi bật của mật mã RSA là ở chỗ *không cần thiết phải giữ bí mật phương pháp mã hóa và giải mã cũng như chìa khóa mã hóa. Chỉ cần giữ bí mật chìa khóa giải mã là đủ*. Chính vì vậy mà mật mã RSA có tên gọi là **mật mã khóa công khai** (*public key cryptography*).

Thoạt nghe chắc các bạn khó hình dung ra một thứ mật mã như vậy. Mật mã RSA được xây dựng dựa trên một kết quả sơ cấp của số học và một sự kiện là rất khó phân tích một số lớn ra thừa số nguyên tố.

Giả sử ta cần chuyển đi một bức điện nào đó. Trước hết các chữ cái và các dấu ngắt câu được chuyển đổi thành các chữ số theo một "từ điển" tiêu chuẩn nào đó. Chẳng hạn theo từ điển ASCII (*American Standard Code for Information Interchange*) đang được sử dụng rộng rãi trong các mạng thông tin thì $a \to 097$, $g \to 071$, $u \to 117$, $! \to 033$, v.v...

Như vậy việc truyền đi một bức điện tương đương với việc truyền đi một dãy các chữ số. Dãy này được cắt thành một số các khối, mỗi khối cho ta một con số. Tóm lại việc chuyển một bức điện có nghĩa là chuyển một dãy số $a_1, a_2, \dots, a_n$.

Để giữ bí mật thông tin ta biến đổi (mã hóa) mỗi số $a$ thành số $b$ theo cách sau:

Lấy hai số nguyên tố khá lớn $p_1$ và $p_2$ (có khoảng $100$ chữ số), nhân chúng với nhau để được số $m = p_1 p_2$. Chọn một số $k$ nguyên tố cùng nhau với $\varphi(m)$, ở đó $\varphi$ là hàm Euler $\varphi(m) = (p_1 - 1)(p_2 - 1)$.

Số $a$ được mã hóa thành số:
$$b \equiv a^k \pmod m.$$

Cặp số $(m, k)$ gọi là **chìa khóa mã hóa**.

Việc mã hóa số $a$ (tức là tìm dư của $a^k$ khi chia cho $m$) được thực hiện nhanh chóng và dễ dàng nhờ sử dụng thuật toán Euclid chạy trên một chương trình mẫu.

Khi nhận được số $b$, để tìm lại số $a$ (giải mã) ta dựa trên nhận xét sau đây:

**Nhận xét.** *Giả sử $k'$ là số thỏa mãn $kk' \equiv 1 \pmod{\varphi(m)}$. Khi đó $b^{k'} \equiv a \pmod m$.*

*Chứng minh.* Thật vậy, ta có $b^{k'} \equiv a^{kk'} \pmod m$. Xét:
$$A = a^{kk'} - a = a\left(a^{kk' - 1} - 1\right).$$
- Nếu $p_i \mid a$ thì $A \vdots p_i$.
- Nếu $p_i \nmid a$ thì $a^{kk' - 1} - 1 \vdots a^{\varphi(m)} - 1 \vdots a^{p_i - 1} - 1 \vdots p_i$ (theo định lí Fermat nhỏ).

Vậy ta luôn có $A \vdots p_i$ ($i = 1, 2$). Vậy $a^{kk'} \equiv a \pmod m$ hay $b^{k'} \equiv a \pmod m$.

Như vậy để khôi phục lại số $a$, ta chỉ cần tìm dư của $b^{k'}$ khi chia cho $m$; số $k'$ gọi là **chìa khóa giải mã**.

Giả sử đối phương của ta bắt được số $b$ và muốn tìm lại số $a$. Đối phương cũng biết được chìa khóa mã hóa $(m, k)$ và phương pháp mã hóa và giải mã (vì ta đã công khai hóa các thông tin này). Muốn có $a$, đối phương phải xác định được số $k'$, tức là phải biết $\varphi(m) = (p_1 - 1)(p_2 - 1)$, hay cũng vậy, phải biết phân tích $m$ ra thừa số nguyên tố. Tuy nhiên rất khó phân tích tiêu chuẩn một số lớn. Hiện tại sử dụng thuật toán tốt nhất và chạy trên máy tính nhanh nhất *phải cần tới hàng thế kỉ để phân tích một số có 100 chữ số ra thừa số nguyên tố!* Thành thử trên thực tế đối phương hoàn toàn bó tay!

Do sự ra đời của mật mã khóa công khai RSA, nhiều nghiên cứu để tìm tòi các phương pháp phân tích tiêu chuẩn đang được tiến hành khẩn trương và được giữ bí mật.

Các bạn trẻ thân mến, qua ví dụ trên các bạn đã thấy rằng toán học nói chung và số học nói riêng không những đẹp mà còn rất có ích nữa.
