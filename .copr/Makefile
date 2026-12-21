.PHONY: srpm

srpm:
	dnf install -y rpmdevtools
	mkdir -p $(CURDIR)/sources
	spectool -g -C $(CURDIR)/sources $(spec)
	rpmbuild -bs \
		--define "_sourcedir $(CURDIR)/sources" \
		--define "_srcrpmdir $(outdir)" \
		$(spec)
