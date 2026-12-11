---
layout: thtt_article
title: "Định lí lớn Fermat và việc tìm tòi chứng minh sơ cấp của nó"
slug: "07-dinh-li-lon-fermat-va-viec-tim-toi-chung-minh-so-cap-cua-no"
section: "Bạn có biết"
author: "Nguyễn Cảnh Toàn"
issue: 202
month: "4"
year: 1994
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/202/07-dinh-li-lon-fermat-va-viec-tim-toi-chung-minh-so-cap-cua-no/
---

Tạp chí TH&TT số 9, 1993 thông báo rằng "định lí lớn Fermat đã được chứng minh". Tiếp đó, trong số 1, 1994, lại thông báo tiếp về việc đã phát hiện ra một chỗ hổng lớn trong chứng minh đó nên định lí này vẫn tiếp tục là một thách thức đối với toán học. Ở số 9, 1993, tác giả thông báo viết: *"... Sau chừng một thế kỉ thất bại trong việc tìm lại chứng minh bỏ quên đó, các nhà toán học đã tin rằng trong thực tế không tồn tại chứng minh sơ cấp với những công cụ của toán học thời kì Fermat."* Bài báo này muốn bổ sung thêm một ít thông tin về những cố gắng tìm tòi chứng minh sơ cấp của nhiều nhà toán học lừng danh.

Trước hết, xin nhắc lại rằng khi $n = 2$ thì phương trình
$$x^n + y^n = z^n \tag{1}$$
có vô số nghiệm. Tập hợp các nghiệm đó được chia thành các tập con, mỗi tập con gồm những nghiệm cùng dạng $(Kx_0, Ky_0, Kz_0)$ chỉ khác nhau ở hệ số $K$ nguyên dương và khi $K = 1$ thì ta có nghiệm $(x_0, y_0, z_0)$ với $x_0, y_0, z_0$ nguyên tố cùng nhau. Có thể coi $(x_0, y_0, z_0)$ như đại diện cho cả tập con. Sau đây, khi nói đến một nghiệm $(x_0, y_0, z_0)$ của $(1)$ thì ta đều ngầm hiểu rằng $x_0, y_0, z_0$ nguyên tố cùng nhau, nghĩa là $(x_0, y_0, z_0)$ đại diện cho cả một tập con vô số nghiệm.

Khi $n = 2$, ta có định lí quen biết sau đây:

**Định lí I.** *Khi $n = 2$ thì điều kiện cần và đủ để $(x_0, y_0, z_0)$ trở thành một nghiệm của $(1)$ là $z_0$ lấy giá trị $u^2 + v^2$ còn $x_0$ và $y_0$ chia nhau hai giá trị $u^2 - v^2$ và $2uv$, với $u$ và $v$ là hai số nguyên dương lấy tùy ý miễn là chúng nguyên tố cùng nhau và chẵn lẻ khác nhau.*

**Nhận xét:** $z_0$ bao giờ cũng lẻ và lớn hơn $x_0, y_0$; còn trong hai số $x_0, y_0$ thì một chẵn, một lẻ. Để cho tiện, ta sẽ gọi số chẵn là $x_0$. Thế thì:
$$x_0 = 2uv, \quad y_0 = u^2 - v^2, \quad z_0 = u^2 + v^2. \tag{2}$$

Bây giờ ta xét đến các trường hợp $n > 2$ và chứng minh rằng $(1)$ không có nghiệm.

Trường hợp đơn giản nhất là trường hợp $n = 4$. Khi đó, đặt $x^2 = X$, $y^2 = Y$, $z^2 = Z$ thì $(1)$ trở thành:
$$X^2 + Y^2 = Z^2. \tag{3}$$

Nếu $(1)$ có một nghiệm $(x_0, y_0, z_0)$ thì $(3)$ sẽ có nghiệm $(X_0, Y_0, Z_0)$ với $X_0 = x_0^2$, $Y_0 = y_0^2$, $Z_0 = z_0^2$. Theo định lí I thì ắt là:
$$X_0 = 2pq, \quad Y_0 = p^2 - q^2, \quad Z_0 = p^2 + q^2$$
trong đó $p, q$ là hai số nguyên dương nào đó nguyên tố cùng nhau và chẵn, lẻ khác nhau. Thay $Y_0$ bằng $y_0^2$, ta có:
$$y_0^2 + q^2 = p^2.$$

$y_0, p, q$ nguyên tố cùng nhau vì mọi ước số chung của chúng phải là ước số chung của $p, q$ mà $p, q$ nguyên tố cùng nhau. Vậy $(y_0, p, q)$ là một nghiệm của $(1)$ (với $n = 2$). Vì $y_0$ lẻ (do $Y_0$ lẻ) nên $q$ phải chẵn. Vậy, theo định lí I, ta có:
$$q = 2ab, \quad y_0 = a^2 - b^2, \quad p = a^2 + b^2,$$
trong đó $a, b$ là hai số nguyên dương nào đó nguyên tố cùng nhau và chẵn, lẻ khác nhau.

Vậy:
$$X_0 = x_0^2 = 2pq = 4ab(a^2 + b^2).$$

Điều đó buộc $ab(a^2 + b^2)$ phải là một chính phương. Nhưng $ab$ và $a^2 + b^2$ nguyên tố cùng nhau vì rằng nếu $d$ là một ước số chung của chúng thì $d$ sẽ chia hết $a^2 + b^2 \pm 2ab$, tức là chia hết $(a \pm b)^2$, và do đó chia hết $a \pm b$ rồi chia hết $(a + b) \pm (a - b)$, tức là chia hết $2a, 2b$; $d$ không thể là $2$ vì nó chia hết số lẻ $a^2 + b^2$ (do $a, b$ chẵn, lẻ khác nhau), vậy $d$ là ước số chung của $a, b$ nên $d = 1$. Vì $ab$ và $a^2 + b^2$ nguyên tố cùng nhau nên muốn cho $ab(a^2 + b^2)$ là một chính phương thì $ab$ và $a^2 + b^2$ đều phải là chính phương. Nhưng $a, b$ cũng nguyên tố cùng nhau nên $a, b$ đều phải là chính phương; vậy ắt phải có những số nguyên dương $r, s, t$ sao cho:
$$a = r^2, \quad b = s^2, \quad a^2 + b^2 = t^2.$$
Do đó:
$$r^4 + s^4 = t^2.$$

Đến đây, ta chú ý rằng vì $a, b$ nguyên tố cùng nhau và chẵn, lẻ khác nhau nên $r, s$ cũng vậy. Mặt khác, trong lập luận ở trên, ta chưa sử dụng giả thiết rằng $z_0^4$ là lũy thừa bậc 4 mà chỉ mới sử dụng giả thiết $z_0^4$ là lũy thừa bậc 2. Vì vậy toàn bộ lập luận ở trên đối với $x_0^4, y_0^4$ và $(z_0^2)^2$ có thể lặp lại hoàn toàn đối với $r^4, s^4$ và $t^2$. Nhưng $r^4 + s^4 < x_0^4 + y_0^4$ vì vế thứ nhất bằng $a^2 + b^2$ tức là bằng $p$ mà
$$p < p^2 + q^2 = Z_0 < Z_0^2 = X_0^2 + Y_0^2 = x_0^4 + y_0^4.$$

Rốt cuộc, từ chỗ giả thiết rằng $(1)$ có nghiệm $(x_0, y_0, z_0)$ khi $n = 4$, ta suy ra được sự tồn tại của $r, s, t$ cũng thỏa mãn $(1)$ (miễn là nhìn vế thứ hai chỉ như một chính phương chứ không phải là lũy thừa bậc 4), chỉ khác là $r^4 + s^4 < x_0^4 + y_0^4$. Lại tiếp tục lập luận đó, ta sẽ đi đến $r'^4 + s'^4 < r^4 + s^4$ v.v... và cứ thế mãi. Điều đó là vô lý trong phạm vi các số nguyên dương khi ta xuất phát từ các số $x_0, y_0$ hữu hạn. Vậy ta có:

**Định lí II.** *Phương trình $(1)$ không có nghiệm khi $n = 4$.*

**Hệ quả:** Phương trình $(1)$ không có nghiệm khi $n$ là một bội số của $4$. Với các trường hợp $n \ne 4$, chứng minh sơ cấp phức tạp hơn nhiều. Dưới đây, chỉ xin nêu vài nét lịch sử:

- $n = 3$: Euler chứng minh năm 1753 trong một bức thư gửi cho Goldbach.
- $n = 5$: Dirichlet chứng minh năm 1825 trong một công trình gửi cho Viện hàn lâm Paris.
- $n = 14$: Dirichlet chứng minh năm 1832.
- $n = 7$: Lamé chứng minh năm 1839.

Với $n = 5$, chứng minh đã dựa vào định lý sau đây: *Nếu $x^5 + y^5 = z^5$ thì một trong các số $x, y, z$ phải chia hết cho $5$.* Định lý này được mở rộng như sau: *nếu $n$ là một số nguyên tố và $2n + 1$ cùng nguyên tố thì từ $x^n + y^n = z^n$ sẽ suy ra hoặc $x$, hoặc $y$, hoặc $z$ chia hết cho $n$.* Sophie Germain còn mở rộng hơn nữa định lý trên và dùng định lý của mình để chứng minh rằng nếu $n$ là một số nguyên tố nhỏ hơn $100$ thì phương trình $(1)$ không có nghiệm dạng $(x_0, y_0, z_0)$ trong đó $x_0, y_0, z_0$ đều không chia hết cho $n$.

Những nhà toán học lừng danh đã đổ công sức ra mà trong khoảng một thế kỷ, cũng chỉ đạt đến những kết quả khiêm tốn như vậy. Nói "khiêm tốn" vì từ những kết quả đó cho đến chỗ chứng minh trọn vẹn (với mọi $n$) còn là xa vời. Hai chữ "thất bại" nêu ra ở số 9, 1993 của TH&TT nên hiểu như thế. Trong thập kỷ 40 của thế kỉ XIX, ý kiến sử dụng số phức để phân tích được $x^n + y^n$ ra thành tích của $n$ thừa số tuyến tính được đề xuất và thảo luận. Trên cơ sở đó, Kummer xây dựng nên lý thuyết của mình. Đây là cái mốc mà từ đó các nhà toán học chuyên nghiệp hầu như tin chắc rằng không thể có chứng minh sơ cấp cho định lý lớn Fermat. Nói "hầu như" có nghĩa là cũng chưa khẳng định hẳn. Bởi lẽ Fermat đã ghi rằng ông ta tìm được chứng minh nhưng tiếc rằng lề sách không đủ chỗ để ghi. Vả chăng, trong lịch sử toán học, đã từng có những bài toán như bài toán Waring mà lời giải sơ cấp lại đến muộn hơn các lời giải cao cấp: năm 1770, Waring xướng lên mà không chứng minh định lý sau đây: *mọi số nguyên $N \ge 1$ có thể biểu diễn thành một tổng $k$ số hạng, mỗi số hạng là một lũy thừa bậc $n$ của một số nguyên dương, số $k$ này phụ thuộc vào $n$: $N = a_1^n + \dots + a_k^n$.*

Từ 1909 đến 1934, nhiều nhà toán học lừng danh (như Hilbert, Vinôgrađôv) đã tham gia giải quyết bài toán với những lời giải cao cấp. Năm 1942, Linnhic mới tìm ra lời giải sơ cấp.

Để kết thúc, xin nói thêm rằng: chân lí thường đơn giản nhưng con đường tìm đến chân lí thường quanh co, phức tạp.
